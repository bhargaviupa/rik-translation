"""Stand-in for WeasyPrint used only by publish/smoke_all.py: HTML(string=...).write_pdf(path) renders nothing and keeps the finished HTML
(the text the builder hands to WeasyPrint, after printfix and the embedder) in the folder named by $RIK_SMOKE_OUT."""
import os, pathlib
class HTML:
    def __init__(self, string=None, base_url=None, **kw): self.s = string or ''
    def write_pdf(self, target=None, *a, **k):
        d = pathlib.Path(os.environ.get('RIK_SMOKE_OUT', '.')); d.mkdir(parents=True, exist_ok=True)
        name = pathlib.Path(str(target)).stem if target else 'out'
        (d / f'{name}.html').write_text(self.s, encoding='utf-8')
