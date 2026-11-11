"""Regenerate committed artifacts, or check determinism without changing the checkout."""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from repository import ROOT, repository_files

GENERATORS = ['build_version.py', 'build_tokens.py', 'build_icons.py', 'build_catalog.py']

def generate(root):
    for name in GENERATORS:
        subprocess.run([sys.executable, str(root / 'tools' / name)], cwd=root, check=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if not args.check:
        generate(ROOT)
        return
    with tempfile.TemporaryDirectory(prefix='evercare-build-') as directory:
        copy = Path(directory) / 'renamed-repository'
        copy.mkdir()
        for source in repository_files():
            target = copy / source.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
        generate(copy)
        changed = [str(p.relative_to(copy)) for p in repository_files(copy)
                   if not (ROOT / p.relative_to(copy)).exists()
                   or p.read_bytes() != (ROOT / p.relative_to(copy)).read_bytes()]
        if changed:
            raise SystemExit('Generated files are stale. Run tools/build.py:\n' + '\n'.join(changed))
    print('Generated artifacts are reproducible and current.')

if __name__ == '__main__':
    main()
