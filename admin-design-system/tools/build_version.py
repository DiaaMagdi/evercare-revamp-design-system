"""Generate release identifiers from canonical repository metadata."""
import json
from repository import ROOT, metadata
release = metadata()
(ROOT / 'scripts/version.js').write_text(
    '/* Generated from design-system.json by tools/build_version.py. */\n'
    'window.DS_RELEASE = Object.freeze(' + json.dumps({
        'name':release['name'], 'version':release['version'], 'released':release['released']
    }, separators=(',', ':')) + ');\n')
print('Generated scripts/version.js')
package_path = ROOT / 'package.json'
if package_path.exists():
    package = json.loads(package_path.read_text())
    package['version'] = release['version']
    package_path.write_text(json.dumps(package, indent=2) + '\n')
    print('Synchronized package.json version')
