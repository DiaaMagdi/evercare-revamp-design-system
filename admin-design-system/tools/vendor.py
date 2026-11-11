"""Copy a complete pinned design system into a consumer, with protected updates."""
import argparse
import json
import shutil
from pathlib import Path
from repository import ROOT, metadata, repository_files, digest, safe_relative

LOCK = 'evercare.lock.json'

def verify(destination, lock):
    if lock.get('name') != metadata()['name'] or lock.get('schemaVersion') != 1:
        raise ValueError('Unrecognized vendor lock; refusing to overwrite.')
    for name, expected in lock['files'].items():
        path = safe_relative(destination, name)
        if not path.is_file() or digest(path) != expected:
            raise ValueError(f'Locally changed or missing managed file: {name}. Resolve it before updating.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dest', type=Path, required=True)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--update', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = args.dest.absolute()
    if raw.is_symlink() or any(p.is_symlink() for p in raw.parents):
        raise ValueError('Destination must not contain symlink components.')
    destination = raw.resolve()
    if destination == ROOT or ROOT.is_relative_to(destination) or destination.is_relative_to(ROOT):
        raise ValueError('Choose a consumer destination outside the source design-system tree.')
    lock_path = destination / LOCK
    old = None
    if lock_path.exists():
        if lock_path.is_symlink():
            raise ValueError('Lock must be a regular file.')
        old = json.loads(lock_path.read_text())
        verify(destination, old)
    if args.check:
        if not old:
            raise ValueError('No vendor lock. Install a release first.')
        print(f"Verified {len(old['files'])} managed files at version {old['version']}.")
        return
    if args.update and not old:
        raise ValueError('Update requires an existing verified vendor lock.')
    if old and not args.update:
        raise ValueError('Already installed; use --check or --update.')
    if not old and destination.exists() and any(destination.iterdir()):
        raise ValueError('Initial installation needs an empty destination; no existing files were changed.')
    sources = repository_files()
    managed = {p.relative_to(ROOT).as_posix():digest(p) for p in sources}
    # Preflight every path before writing anything, including newly added upstream files.
    for name in managed:
        target = safe_relative(destination, name)
        if target.exists() and (not old or name not in old['files']):
            raise ValueError(f'New managed path conflicts with a consumer file: {name}')
        if any(parent.exists() and not parent.is_dir() for parent in target.parents):
            raise ValueError(f'Non-directory parent blocks {name}')
    destination.mkdir(parents=True, exist_ok=True)
    for source in sources:
        target = safe_relative(destination, source.relative_to(ROOT).as_posix())
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    # Only remove obsolete files whose prior hashes were verified above; leave consumer files alone.
    if old:
        for name in set(old['files']) - set(managed):
            safe_relative(destination, name).unlink()
    release = metadata()
    lock = {'schemaVersion':1,'name':release['name'],'version':release['version'],
            'source':'Complete local copy of the selected upstream release; pin its tag/commit in consumer documentation.',
            'files':managed}
    temporary = destination / (LOCK + '.tmp')
    temporary.write_text(json.dumps(lock,indent=2)+'\n')
    temporary.replace(lock_path)
    print(f"Installed {release['name']} {release['version']}: {len(managed)} files into {destination}")

if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError) as error:
        raise SystemExit(str(error))
