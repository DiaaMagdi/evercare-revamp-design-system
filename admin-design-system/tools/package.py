"""Create a complete versioned release without parent-folder or Git assumptions."""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path
from repository import ROOT, metadata, repository_files, inventory

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='Optional ZIP location; default is repository dist/.')
    args = parser.parse_args()
    release = metadata()
    prefix = f"{release['name']}-{release['version']}"
    archive = args.output.resolve() if args.output else ROOT / 'dist' / (prefix + '.zip')
    archive.parent.mkdir(parents=True, exist_ok=True)
    manifest = {'name':release['name'], 'version':release['version'], 'files':inventory()}
    manifest_bytes = (json.dumps(manifest, indent=2) + '\n').encode()
    files = repository_files()
    timestamp = tuple(map(int, release['released'].split('-'))) + (0,0,0)
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as bundle:
        for source in files:
            info = zipfile.ZipInfo(prefix + '/' + source.relative_to(ROOT).as_posix(), timestamp)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, source.read_bytes())
        info = zipfile.ZipInfo(prefix + '/package-manifest.json', timestamp)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o100644 << 16
        bundle.writestr(info, manifest_bytes)
    with zipfile.ZipFile(archive) as bundle:
        assert bundle.testzip() is None, 'Archive CRC failed'
        expected = {prefix + '/' + entry['path'] for entry in manifest['files']} | {prefix + '/package-manifest.json'}
        assert set(bundle.namelist()) == expected, 'Archive inventory mismatch'
        for entry in manifest['files']:
            assert hashlib.sha256(bundle.read(prefix + '/' + entry['path'])).hexdigest() == entry['sha256']
    checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix('.zip.sha256').write_text(f'{checksum}  {archive.name}\n')
    print(json.dumps({'archive':str(archive),'version':release['version'],
                      'files':len(files)+1,'bytes':archive.stat().st_size,
                      'sha256':checksum,'crc':'passed','inventory':'passed'},indent=2))

if __name__ == '__main__':
    main()
