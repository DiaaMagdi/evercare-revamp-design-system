"""Regression tests for actual relocation, packaging and consumer-update failure modes."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from repository import repository_files

class PortableRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='evercare-portability-', dir=str(Path(tempfile.gettempdir()).resolve()))
        self.base = Path(self.temp.name)
        self.source = self.base / 'renamed source with spaces'
        self.consumer = self.base / 'another project' / 'vendor' / 'evercare'
        for path in repository_files():
            target = self.source / path.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)

    def tearDown(self):
        self.temp.cleanup()

    def run_tool(self, name, *args, success=True):
        result = subprocess.run([sys.executable, str(self.source / 'tools' / name), *map(str,args)],
                                cwd=self.base, capture_output=True, text=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, 'Expected refusal, but command succeeded')
        return result

    def install(self):
        return self.run_tool('vendor.py', '--dest', self.consumer)

    def test_renamed_isolated_checkout_builds_and_validates(self):
        self.run_tool('build.py', '--check')
        self.run_tool('validate.py')
        self.assertFalse((self.base / 'newsletter-system').exists())

    def test_generated_drift_is_detected_without_overwriting_source(self):
        path = self.source / 'tokens/design-tokens.css'
        path.write_text(path.read_text() + '\n/* accidental manual edit */\n')
        original = path.read_bytes()
        self.run_tool('build.py', '--check', success=False)
        self.assertEqual(path.read_bytes(), original)

    def test_package_is_complete_reproducible_and_excludes_local_state(self):
        for name in ['.git/config', '.env', 'docs/.env.local', 'assets/.DS_Store', 'docs/__pycache__/local.pyc']:
            path = self.source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('MUST NOT BE PACKAGED')
        self.run_tool('package.py')
        archive = next((self.source / 'dist').glob('*.zip'))
        first = archive.read_bytes()
        self.run_tool('package.py')
        self.assertEqual(archive.read_bytes(), first)
        with zipfile.ZipFile(archive) as bundle:
            names = bundle.namelist()
            self.assertTrue(any(n.endswith('/AGENTS.md') for n in names))
            self.assertTrue(any('/.github/workflows/validate.yml' in n for n in names))
            self.assertTrue(any(n.endswith('/starter/index.html') for n in names))
            self.assertFalse(any('/.git/' in n or '.env' in n or '__pycache__' in n or n.endswith('.zip') for n in names))
            manifest_path = next(n for n in names if n.endswith('/package-manifest.json'))
            manifest = json.loads(bundle.read(manifest_path))
            prefix = manifest_path.rsplit('/',1)[0] + '/'
            self.assertEqual(len(names),len(manifest['files'])+1)
            for entry in manifest['files']:
                self.assertEqual(hashlib.sha256(bundle.read(prefix+entry['path'])).hexdigest(),entry['sha256'])
            unpacked = self.base / 'extracted'
            bundle.extractall(unpacked)
        repo = next(unpacked.iterdir())
        result = subprocess.run([sys.executable,str(repo/'tools/validate.py')],cwd=self.base,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)

    def test_fresh_vendor_install_and_integrity_check(self):
        self.install()
        lock = json.loads((self.consumer/'evercare.lock.json').read_text())
        self.assertEqual(lock['version'],json.loads((self.source/'design-system.json').read_text())['version'])
        self.assertTrue((self.consumer/'styles/evercare.css').exists())
        self.assertTrue((self.consumer/'AGENTS.md').exists())
        self.run_tool('vendor.py','--dest',self.consumer,'--check')

    def test_refuses_unmanaged_nonempty_destination(self):
        self.consumer.mkdir(parents=True)
        custom = self.consumer/'app.css'
        custom.write_text('my styles')
        self.run_tool('vendor.py','--dest',self.consumer,success=False)
        self.assertEqual(custom.read_text(),'my styles')
        self.assertFalse((self.consumer/'design-system.json').exists())

    def test_modified_vendor_files_block_update_before_writes(self):
        self.install()
        modified = self.consumer/'styles/system.css'
        modified.write_text('consumer customization')
        before = (self.consumer/'evercare.lock.json').read_bytes()
        self.run_tool('vendor.py','--dest',self.consumer,'--update',success=False)
        self.assertEqual(modified.read_text(),'consumer customization')
        self.assertEqual((self.consumer/'evercare.lock.json').read_bytes(),before)

    def test_upgrade_replaces_managed_removes_obsolete_preserves_consumer_files(self):
        obsolete = self.source/'docs/obsolete-test.md'
        obsolete.write_text('old managed document')
        self.install()
        (self.consumer/'consumer-notes.txt').write_text('keep me')
        obsolete.unlink()
        (self.source/'docs/new-test.md').write_text('new managed document')
        meta = self.source/'design-system.json'
        data=json.loads(meta.read_text());data['version']='1.2.0';meta.write_text(json.dumps(data))
        self.run_tool('build_version.py')
        self.run_tool('vendor.py','--dest',self.consumer,'--update')
        self.assertFalse((self.consumer/'docs/obsolete-test.md').exists())
        self.assertEqual((self.consumer/'docs/new-test.md').read_text(),'new managed document')
        self.assertEqual((self.consumer/'consumer-notes.txt').read_text(),'keep me')
        self.assertEqual(json.loads((self.consumer/'evercare.lock.json').read_text())['version'],'1.2.0')
        self.run_tool('vendor.py','--dest',self.consumer,'--check')

    def test_new_managed_file_collision_blocks_update(self):
        self.install()
        (self.consumer/'docs/new-test.md').write_text('consumer owned')
        (self.source/'docs/new-test.md').write_text('upstream owned')
        self.run_tool('vendor.py','--dest',self.consumer,'--update',success=False)
        self.assertEqual((self.consumer/'docs/new-test.md').read_text(),'consumer owned')

    def test_lock_path_traversal_is_rejected(self):
        self.install()
        path=self.consumer/'evercare.lock.json';lock=json.loads(path.read_text())
        lock['files']['../outside.txt']='irrelevant';path.write_text(json.dumps(lock))
        result=self.run_tool('vendor.py','--dest',self.consumer,'--check',success=False)
        self.assertIn('Unsafe managed path',result.stderr)

    def test_symlinked_distribution_asset_is_rejected(self):
        (self.source/'assets/external.txt').symlink_to(self.base/'outside.txt')
        self.run_tool('package.py',success=False)

if __name__ == '__main__':
    unittest.main()
