import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from handle_validation_claim_audit.audit import audit, claims, prose, source_evidence
from handle_validation_claim_audit.phrases import GENERIC_NAMES, HANDLEVALIDATION, NOHANDLEVALIDATION, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_lists(self):
        self.assertEqual((len(HANDLEVALIDATION), len(NOHANDLEVALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        for seq in (HANDLEVALIDATION, NOHANDLEVALIDATION, GENERIC_NAMES):
            self.assertEqual(len(seq), len(set(seq)))
        self.assertFalse(set(HANDLEVALIDATION) & set(NOHANDLEVALIDATION))
        self.assertTrue(all(any(y in n for y in HANDLEVALIDATION) for n in NOHANDLEVALIDATION))
        self.assertEqual(set(README_PROSE_BAN), set(HANDLEVALIDATION + NOHANDLEVALIDATION))

    def test_claims(self):
        for phrase in HANDLEVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0])
        for phrase in NOHANDLEVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate handle\n```')), (False, False))
        self.assertTrue(claims(prose('`validate handle`'))[0])
        self.assertEqual(claims("doesn't validate handle"), (False, True))

    def test_idutils(self):
        for src in ('from idutils import is_handle\nis_handle(x)', 'from idutils import is_handle as check\ncheck(x)', 'import idutils\nidutils.is_handle(x)', 'import idutils as iu\niu.is_handle(x)'):
            with self.subTest(src=src): self.assertTrue(source_evidence(src))
        for src in ('is_handle(x)', 'obj.is_handle(x)', 'import idutils as iu\niu = None\niu.is_handle(x)', 'from idutils import is_handle\ndef is_handle(x): pass\nis_handle(x)', 'import idutils.is_handle\nidutils.is_handle(x)'):
            with self.subTest(src=src): self.assertFalse(source_evidence(src))

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(source_evidence('obj.' + name + '(x)'))
                self.assertTrue(source_evidence('from pkg import ' + name + ' as check\ncheck(x)'))
                self.assertFalse(source_evidence(name + '(x)'))
                self.assertFalse(source_evidence('def ' + name + '(x): pass\nobj.' + name + '(x)'))
        self.assertTrue(source_evidence('result = object()\nresult.validate_handle(x)'))
        for name in ('handle', 'is_handle', 'normalize_handle', 'handle_regexp', 'to_url', 'detect_identifier_schemes', 'normalize_pid'):
            with self.subTest(name=name): self.assertFalse(source_evidence('obj.' + name + '(x)'))

    def test_not_evidence(self):
        snippets = ['import idutils\nidutils.' + name + '(x)' for name in ('normalize_handle', 'normalize_pid', 'to_url', 'detect_identifier_schemes', 'is_doi', 'is_urn', 'is_ark', 'is_url', 'is_swh', 'is_uniprot')]
        snippets += ['idutils.handle_regexp.match(x)', 'idutils.handle_regexp.search(x)', 're.match(x,y)', 'validators.handle(x)', 'stdnum.handle.validate(x)', '# obj.validate_handle(x)\nx="validate handle"', 'import subprocess\nsubprocess.run(["checker"])', 'def broken(']
        for src in snippets:
            with self.subTest(src=src): self.assertFalse(source_evidence(src))
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p/'README.md').write_text('validate handle')
            (p/'a.py').write_text('import idutils')
            (p/'b.py').write_text('idutils.is_handle(x)')
            self.assertEqual(audit(p)['findings'][0]['severity'], 'HIGH')

    def test_cli(self):
        def run(*args): return subprocess.run([sys.executable, '-m', 'handle_validation_claim_audit', *args], text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/no/such/path').returncode, 1)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p/'README.md').write_text('validate handle')
            r = run('audit', tmp, '--json')
            self.assertEqual(r.returncode, 2)
            self.assertEqual(json.loads(r.stdout)['findings'][0]['severity'], 'HIGH')
            (p/'tests').mkdir()
            (p/'tests/test_x.py').write_text('import idutils\nidutils.is_handle(x)')
            self.assertEqual(run('audit', tmp).returncode, 0)
            self.assertEqual(run('audit', tmp, '--fail-on', 'medium').returncode, 2)
            (p/'impl.py').write_text('import idutils\nidutils.is_handle(x)')
            self.assertEqual(run('audit', tmp).returncode, 0)
            (p/'README.md').write_text('does not validate handle')
            self.assertEqual(run('audit', tmp).returncode, 2)
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(claims(prose((root/'README.md').read_text())), (False, False))
        self.assertEqual(audit(root)['findings'], [])


if __name__ == '__main__':
    unittest.main()
