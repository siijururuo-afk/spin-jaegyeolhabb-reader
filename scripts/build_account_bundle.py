"""Regenerate one account bundle after Muse edits its JSON archive."""
import json
import pathlib
import re
import sys

handle = sys.argv[1]
if not re.fullmatch(r'[A-Za-z0-9_-]+', handle):
    raise ValueError('Invalid account handle')
root = pathlib.Path(__file__).resolve().parent.parent
archive = json.loads((root / 'archives' / (handle + '.json')).read_text(encoding='utf8'))
output = 'window.SPIN_ARCHIVES = window.SPIN_ARCHIVES || {};\n'
output += 'window.SPIN_ARCHIVES[' + json.dumps(handle) + '] = ' + json.dumps(archive, ensure_ascii=False) + ';\n'
(root / ('accounts-' + handle + '.js')).write_text(output, encoding='utf8')
