"""Generate the browser release identifier from canonical repository metadata."""
import json
from repository import ROOT, metadata
release = metadata()
(ROOT / 'scripts/version.js').write_text(
    '/* Generated from design-system.json by tools/build_version.py. */\n'
    'window.DS_RELEASE = Object.freeze(' + json.dumps({
        'name':release['name'], 'version':release['version'], 'released':release['released']
    }, separators=(',', ':')) + ');\n')
print('Generated scripts/version.js')
