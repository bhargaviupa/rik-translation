#!/usr/bin/env python3
"""Translate the windows of a prose volume (Vols 31, 33, 34, 35: tools/nk/nk.py) through the Anthropic Message Batches API (half price, no agents).

  python3 tools/nk/nk_api.py plan    N [--letters 9000] [--model claude-sonnet-5-5] [--effort medium]
        builds the windows (nk.py plan, if volN/nk/windows.json is missing), prepares volN/nk/work/wNNNN/kn.md for every window, counts the input tokens with the
        API's free token counter (if the API refuses, a rough estimate by letters is printed and marked as such) and prints the cost estimate. Nothing is sent.
  python3 tools/nk/nk_api.py submit  N          ONE batch with every window not yet done (this spends money); the id is kept in volN/nk/api_batch.json
  python3 tools/nk/nk_api.py status  N
  python3 tools/nk/nk_api.py collect N          writes each window's en.md from the answers and runs `nk.py done` window after window IN ORDER (gates, append, commit, push);
        stops at the first window whose gates fail and prints the gate text: repair WIN/en.md by hand (or `resend`), then run collect again (finished windows are skipped).
  python3 tools/nk/nk_api.py resend  N K        one direct (non-batch) request for window K with its gate problems appended (about 3x the batch price)

Key: RIK_API_KEY (never printed). The model has no tools; it answers <en> … </en> (the window's en.md as tools/nk/BRIEF.md describes it).
Batch prices are half of PRICES; real usage and cost per window go to volN/parts/batch_costs.md."""
import os, re, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nk
ROOT = nk.ROOT
PRICES = {'claude-sonnet-5-5': (2.0, 10.0), 'claude-opus-5-5': (4.0, 20.0), 'claude-haiku-5-5': (0.10, 0.50)}   # USD per MTok (input, output), list price; batch = 50 %
HEADER = """You translate one window (whole paragraphs, about 5 printed pages) of a 1949-52 Kannada edition of the Rig-Veda series (the Aitareya Brahmana with Sayana's Sanskrit commentary and H. P. Venkata Rao's Kannada explanation) into English for a scholarly edition.
You have NO tools here: ignore every instruction below about reading files, running commands or opening other files. The user message is the window's kn.md (paragraphs `[Pnnnnn] (PDF p. K)` followed by the Kannada text).
Answer with exactly this and nothing else:
<en>
[Pnnnnn]
English of that paragraph.

[Pnnnnn]
...
</en>
Every id of kn.md exactly once, in order, each alone on its line in square brackets. The translator brief follows.

"""

def client():
    import anthropic
    key = os.environ.get('RIK_API_KEY') or os.environ.get('ANTHROPIC_API_KEY')
    if not key: sys.exit('no API key in the environment (RIK_API_KEY)')
    return anthropic.Anthropic(api_key=key)
def P(n): return nk.paths(n)
def sfile(n): return os.path.join(P(n)['nk'], 'api_batch.json')
def load(n): return json.load(open(sfile(n))) if os.path.exists(sfile(n)) else {}
def save(n, st): os.makedirs(P(n)['nk'], exist_ok=True); json.dump(st, open(sfile(n), 'w'), indent=1)
def wdir(n, k): return os.path.join(P(n)['work'], f'w{k:04d}')
def system_blocks():
    brief = open(os.path.join(ROOT, 'tools', 'nk', 'BRIEF.md'), encoding='utf-8').read()
    return [{'type': 'text', 'text': HEADER + brief, 'cache_control': {'type': 'ephemeral'}}]
def prepare(n):
    """kn.md of every window (as nk.py next writes it, without the 'end of what is translated' context, which a batch cannot have)."""
    W = json.load(open(P(n)['win'], encoding='utf-8'))['windows']
    for k, w in enumerate(W, 1):
        os.makedirs(wdir(n, k), exist_ok=True)
        open(os.path.join(wdir(n, k), 'kn.md'), 'w', encoding='utf-8').write('\n\n'.join(f"[{p['id']}] (PDF p. {p['p0']})\n{p['kn']}" for p in w) + '\n')
    return W
def params(n, k, model, effort, extra=''):
    kn = open(os.path.join(wdir(n, k), 'kn.md'), encoding='utf-8').read()
    return dict(model=model, max_tokens=32000, system=system_blocks(), output_config={'effort': effort}, messages=[{'role': 'user', 'content': kn + extra}])

def cmd_plan(n, a):
    opt = lambda key, d: a[a.index(key) + 1] if key in a else d
    model = opt('--model', 'claude-sonnet-5-5'); effort = opt('--effort', 'medium'); letters = int(opt('--letters', 9000))
    if not os.path.exists(P(n)['win']): nk.plan(n, letters)
    W = prepare(n); letters_total = sum(len(p['kn']) for w in W for p in w); tot = 0; exact = True
    try:
        cl = client()
        for k in range(1, len(W) + 1):
            p = params(n, k, model, effort); tot += cl.messages.count_tokens(model=model, system=p['system'], messages=p['messages']).input_tokens
    except Exception as e:
        exact = False; tot = int(letters_total * 1.0) + len(W) * 6000
        print('token counter unavailable (%s: %s); ROUGH ESTIMATE by letters (1 token per Kannada letter + 6k brief per window)' % (type(e).__name__, str(e)[:90]))
    pi, po = PRICES.get(model, (0, 0)); out_lo, out_hi = tot * 0.4, tot * 0.9
    print(f'vol{n}: {len(W)} windows, {letters_total} Kannada letters, {tot} input tokens ({"counted" if exact else "rough"}), model {model}, effort {effort}')
    print(f'batch cost estimate: input ${tot * pi / 2e6:.2f} + output ${out_lo * po / 2e6:.2f} to ${out_hi * po / 2e6:.2f}  (output assumed 0.4-0.9 x input; the real figure is measured per window)')
    save(n, dict(model=model, effort=effort, windows=len(W), batch_id=None, exact=exact))

def cmd_submit(n, a):
    from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
    from anthropic.types.messages.batch_create_params import Request
    st = load(n)
    if not st.get('windows'): sys.exit('run plan first')
    if st.get('batch_id'): sys.exit(f"a batch is already recorded ({st['batch_id']}): use status / collect")
    done = nk.state(n)[1]
    reqs = [Request(custom_id=f'w{k:04d}', params=MessageCreateParamsNonStreaming(**params(n, k, st['model'], st['effort']))) for k in range(done + 1, st['windows'] + 1)]
    b = client().messages.batches.create(requests=reqs); st['batch_id'] = b.id; st['first'] = done + 1; save(n, st)
    print('submitted', b.id, b.processing_status, len(reqs), 'requests')

def cmd_status(n, a):
    st = load(n); b = client().messages.batches.retrieve(st['batch_id']); c = b.request_counts
    print(b.id, b.processing_status, f'processing {c.processing} succeeded {c.succeeded} errored {c.errored} canceled {c.canceled} expired {c.expired}')

def en_of(text):
    m = re.search(r'<en>\s*(.*?)\s*</en>', text, re.S)
    return (m.group(1) if m else None)

def log_cost(n, k, model, usage, batch=True):
    pi, po = PRICES.get(model, (0, 0)); f = 0.5 if batch else 1.0
    cost = f * (usage.input_tokens * pi + usage.output_tokens * po + getattr(usage, 'cache_read_input_tokens', 0) * pi * 0.1 + getattr(usage, 'cache_creation_input_tokens', 0) * pi * 1.25) / 1e6
    os.makedirs(P(n)['d'] + '/parts', exist_ok=True)
    open(os.path.join(P(n)['d'], 'parts', 'batch_costs.md'), 'a', encoding='utf-8').write(f'| w{k:04d} | {model} | in {usage.input_tokens} out {usage.output_tokens} | ${cost:.3f} |{"" if batch else " direct"}\n')
    return cost

def cmd_collect(n, a):
    st = load(n); cl = client()
    if cl.messages.batches.retrieve(st['batch_id']).processing_status != 'ended': sys.exit('batch not ended yet: run status')
    res = {r.custom_id: r for r in cl.messages.batches.results(st['batch_id'])}; total = 0.0
    for k in range(1, st['windows'] + 1):
        if k <= nk.state(n)[1]: continue
        r = res.get(f'w{k:04d}')
        if r is None or r.result.type != 'succeeded': print(f'w{k:04d}: no answer ({r.result.type if r else "missing"}): use resend'); sys.exit(1)
        msg = r.result.message; text = ''.join(b.text for b in msg.content if b.type == 'text'); en = en_of(text)
        if en is None: print(f'w{k:04d}: no <en> block in the answer (stop reason {msg.stop_reason}): use resend'); sys.exit(1)
        if not os.path.exists(os.path.join(wdir(n, k), 'en.md')) or open(os.path.join(wdir(n, k), 'en.md'), encoding='utf-8').read().strip() != en.strip():
            open(os.path.join(wdir(n, k), 'en.md'), 'w', encoding='utf-8').write(en.strip() + '\n'); total += log_cost(n, k, st['model'], msg.usage)
        nk.done(n, wdir(n, k), 'batch API')           # exits 1 with the gate text on a failure
    print(f'collected; cost of the windows written in this run ${total:.2f}')

def cmd_resend(n, a):
    k = int(a[0]); st = load(n); wd = wdir(n, k); cl = client(); extra = ''
    if os.path.exists(os.path.join(wd, 'en.md')):
        try:
            w, got, prob = nk.gates(n, wd, k)
            if prob: extra = '\n\nYour previous answer failed these checks; answer again, complete, and fix them:\n' + '\n'.join('- ' + x for x in prob[:30])
        except Exception as e: extra = ''
    msg = cl.messages.create(**params(n, k, st['model'], st['effort'], extra)); text = ''.join(b.text for b in msg.content if b.type == 'text'); en = en_of(text)
    if en is None: sys.exit(f'no <en> block (stop reason {msg.stop_reason})')
    open(os.path.join(wd, 'en.md'), 'w', encoding='utf-8').write(en.strip() + '\n'); print(f'w{k:04d} re-sent, cost ${log_cost(n, k, st["model"], msg.usage, batch=False):.3f}; now run collect')

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    c, n = a[0], int(a[1])
    {'plan': cmd_plan, 'submit': cmd_submit, 'status': cmd_status, 'collect': cmd_collect, 'resend': cmd_resend}.get(c, lambda *_: sys.exit(__doc__))(n, a[2:])
