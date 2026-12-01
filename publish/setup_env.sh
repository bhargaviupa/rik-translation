#!/usr/bin/env bash
# One command that makes a fresh container ready to build the volumes (HANDBOOK §8; user, Nov 29 2026: the container loses its libraries and fonts).
#   bash publish/setup_env.sh
# Installs the Python libraries and the Devanagari/Kannada fonts, then checks them.  Without the fonts a PDF still builds but with other glyphs
# and other page counts, so a build is only comparable with another after this has run.
set -u
pip install -q indic-transliteration rapidfuzz openpyxl weasyprint pypandoc lxml pillow 2>&1 | grep -v "WARNING: Running pip as the 'root'" | tail -2
if ! fc-list | grep -qi "lohit.*deva\|noto.*devanagari"; then
  apt-get update -q >/dev/null 2>&1; apt-get install -y -q fonts-noto-core fonts-lohit-deva fonts-lohit-knda >/dev/null 2>&1
fi
python3 - <<'PY'
import importlib.util, subprocess, sys
bad = [m for m in ('indic_transliteration', 'rapidfuzz', 'openpyxl', 'weasyprint', 'lxml') if importlib.util.find_spec(m) is None]
fonts = subprocess.run(['fc-list'], capture_output=True, text=True).stdout.lower()
miss = [n for n, k in (('Devanagari', 'devanagari'), ('Kannada', 'kannada')) if k not in fonts]
print('python libraries:', 'OK' if not bad else 'MISSING ' + ', '.join(bad))
print('fonts:', 'OK' if not miss else 'MISSING ' + ', '.join(miss))
sys.exit(1 if bad or miss else 0)
PY
