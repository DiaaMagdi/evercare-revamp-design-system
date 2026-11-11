"""Shared allowlisted repository inventory. No dependency on Git or a parent checkout."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_PARTS = {'.git', '.codex', '.venv', 'node_modules', '__pycache__', 'dist'}
EXCLUDED_NAMES = {'.DS_Store', 'package-manifest.json', 'evercare.lock.json'}

def metadata(root=ROOT):
    return json.loads((root / 'design-system.json').read_text())

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def repository_files(root=ROOT):
    config = metadata(root)['distribution']
    candidates = [root / name for name in config['files']]
    for name in config['directories']:
        directory = root / name
        if directory.is_symlink():
            raise ValueError(f'Symlinked distribution directory: {name}')
        candidates.extend(directory.rglob('*'))
    result = []
    for path in candidates:
        relative = path.relative_to(root)
        if any(part in EXCLUDED_PARTS for part in relative.parts):
            continue
        if path.name in EXCLUDED_NAMES or path.name.startswith('.env') or path.suffix in {'.zip', '.pyc', '.pyo'}:
            continue
        if path.is_symlink():
            raise ValueError(f'Symlinks are not portable release files: {relative}')
        if path.is_file():
            result.append(path)
        elif str(relative) in config['files']:
            raise ValueError(f'Missing required repository file: {relative}')
    return sorted(set(result))

def inventory(root=ROOT):
    return [{'path':str(p.relative_to(root)).replace('\\','/'),
             'bytes':p.stat().st_size,'sha256':digest(p)} for p in repository_files(root)]

def safe_relative(root, name):
    relative = Path(name)
    if relative.is_absolute() or '..' in relative.parts or '\\' in name:
        raise ValueError(f'Unsafe managed path: {name}')
    result = root / relative
    if result.is_symlink() or any(parent.is_symlink() for parent in result.parents if parent != root.parent):
        raise ValueError(f'Symlink in managed path: {name}')
    if not result.resolve().is_relative_to(root.resolve()):
        raise ValueError(f'Path escapes destination: {name}')
    return result
