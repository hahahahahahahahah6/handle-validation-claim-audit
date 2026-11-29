"""Offline documentation and Python source audit."""
import argparse
import ast
import json
import os
from pathlib import Path
import re
import sys

from . import __version__
from .phrases import GENERIC_NAMES, HANDLEVALIDATION, NOHANDLEVALIDATION


def _pattern(phrases):
    return re.compile(r'(?<!\w)(?:' + '|'.join(re.escape(p) for p in sorted(phrases, key=lambda p: (-len(p), p))) + r')(?!\w)')

YES = _pattern(HANDLEVALIDATION)
NO = _pattern(NOHANDLEVALIDATION)


def claims(text):
    text = text.lower().replace("n't", " not").replace('-', ' ')
    text = re.sub(r'\s+', ' ', text)
    negative = bool(NO.search(text))
    positive = bool(YES.search(NO.sub(lambda m: ' ' * len(m.group()), text)))
    return positive, negative


def prose(text):
    lines = []
    fence = None
    for line in text.splitlines():
        m = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
                fence = None
            lines.append('')
        elif m:
            fence = m.group(1)
            lines.append('')
        else:
            lines.append(line)
    return '\n'.join(lines)


def source_evidence(text):
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return False
    modules, routes, imports, bound, definitions = set(), {}, set(), set(), set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            definitions.add(node.name)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.asname or alias.name.split('.')[0]
                imports.add(name)
                if alias.name == 'idutils':
                    modules.add(name)
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            for alias in node.names:
                if alias.name == '*':
                    continue
                name = alias.asname or alias.name
                imports.add(name)
                if alias.name in GENERIC_NAMES or (node.module == 'idutils' and alias.name == 'is_handle'):
                    routes[name] = alias.name
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                bound.update(n.id for n in ast.walk(target) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store))
        elif isinstance(node, (ast.With, ast.AsyncWith)):
            for item in node.items:
                if item.optional_vars:
                    bound.update(n.id for n in ast.walk(item.optional_vars) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store))
    shadows = bound | definitions
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if isinstance(func, ast.Name):
            route = routes.get(func.id)
            if route and func.id not in shadows and route not in definitions:
                return True
        elif isinstance(func, ast.Attribute):
            base = func.value
            base_shadowed = isinstance(base, ast.Name) and base.id in imports and base.id in shadows
            if base_shadowed or func.attr in definitions:
                continue
            if func.attr in GENERIC_NAMES:
                return True
            if func.attr == 'is_handle' and isinstance(base, ast.Name) and base.id in modules:
                return True
    return False


def _files(root, ignores):
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=lambda e: (_ for _ in ()).throw(e)):
        path = Path(directory)
        dirs[:] = sorted(d for d in dirs if not (path / d).is_symlink() and not _ignored((path / d).relative_to(root), ignores))
        for name in sorted(files):
            file = path / name
            rel = file.relative_to(root)
            if not file.is_symlink() and not _ignored(rel, ignores):
                yield file, rel


def _ignored(path, ignores):
    value = path.as_posix()
    return any(value == p.rstrip('/') or value.startswith(p.rstrip('/') + '/') for p in ignores if p)


def audit(root, ignores=()):
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        raise OSError('repository is not a readable directory: ' + str(root))
    yes = no = prod = test = False
    evidence = []
    for path, rel in _files(root, ignores):
        parts = rel.parts
        if (rel.as_posix() == 'README.md' or ('docs' in parts[:-1] and path.suffix == '.md')):
            text = prose(path.read_text(encoding='utf-8'))
            for paragraph in re.split(r'\n\s*\n', text):
                y, n = claims(paragraph)
                yes |= y
                no |= n
        elif path.suffix == '.py' and not any(x in parts[:-1] for x in ('fixtures', 'docs', 'examples')):
            is_test = 'tests' in parts[:-1] or path.name.startswith('test_') or path.name.endswith('_test.py')
            if source_evidence(path.read_text(encoding='utf-8')):
                evidence.append(rel.as_posix())
                if is_test:
                    test = True
                else:
                    prod = True
    findings = []
    if yes and not prod:
        findings.append({'id': 'documented-handle-validation-claim-false', 'severity': 'MEDIUM' if test else 'HIGH', 'message': 'Documented positive claim has ' + ('only test evidence.' if test else 'no source evidence.')})
    if no and prod:
        findings.append({'id': 'documented-no-handle-validation-claim-false', 'severity': 'HIGH', 'message': 'Documented negative claim conflicts with production evidence.'})
    return {'findings': findings, 'evidence': evidence}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, self.prog + ': error: ' + message + '\n')


def main(argv=None):
    parser = Parser(prog='handle-validation-claim-audit')
    parser.add_argument('--version', action='version', version=__version__)
    sub = parser.add_subparsers(dest='command', required=True, parser_class=Parser)
    run = sub.add_parser('audit')
    run.add_argument('repo', nargs='?', default='.')
    run.add_argument('--json', action='store_true')
    run.add_argument('--verbose', action='store_true')
    run.add_argument('--ignore', action='append', default=[])
    run.add_argument('--fail-on', choices=('high', 'medium'), default='high')
    args = parser.parse_args(argv)
    try:
        result = audit(args.repo, args.ignore)
    except (OSError, UnicodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if not result['findings']:
            print('PASS')
        for finding in result['findings']:
            print('{} {}: {}'.format(finding['severity'], finding['id'], finding['message']))
        if args.verbose:
            for item in result['evidence']:
                print('Evidence: ' + item)
    return 2 if any(f['severity'] == 'HIGH' or args.fail_on == 'medium' for f in result['findings']) else 0
