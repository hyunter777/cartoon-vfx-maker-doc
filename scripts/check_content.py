"""Audit the public file set, the public wording rules and the generated local links."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_FILES = frozenset('''
.gitignore
LICENSE
README.md
SUPPORT.md
mkdocs.yml
requirements.txt
.github/ISSUE_TEMPLATE/config.yml
.github/ISSUE_TEMPLATE/bug_report.yml
deployment/pages-workflow.yml
deployment/welcome.md
scripts/build.py
scripts/check_content.py
docs/en/index.md
docs/en/quick-start.md
docs/en/dependencies.md
docs/en/editor.md
docs/en/export.md
docs/en/runtime.md
docs/en/effects.md
docs/en/faq.md
docs/en/changelog.md
docs/en/support-license.md
docs/en/assets/styles.css
'''.split())
# BRIEF.md and RESULT.md are the task material for this documentation pass; the
# workflow template is activated by hand. None of them belongs to the published manual.
PUBLIC_FILES |= {'docs/en/assets/images/angle-key.png', 'docs/en/assets/images/category-fire.png', 'docs/en/assets/images/combos.png', 'docs/en/assets/images/editor-parts.png', 'docs/en/assets/images/export-window.png', 'docs/en/assets/images/first-open.png', 'docs/en/assets/images/overview.png', 'docs/en/assets/images/prefab-hierarchy.png', 'docs/en/assets/images/properties.png', 'docs/en/assets/images/search-slash.png', 'docs/en/assets/images/sprite-renderer.png', 'docs/en/assets/images/vol3-effects.png', 'docs/en/assets/images/vol3-layers.png'}
OPTIONAL_PUBLIC_FILES = {'.github/workflows/pages.yml', 'BRIEF.md', 'RESULT.md'}
IGNORED = {'.git', '.venv', '.build', '.cache', 'site', '__pycache__', '.pytest_cache'}

# Wording rules for anything a customer reads: no names of generation tools or
# models, no names of other games or other companies' products, and none of the
# words that promise art made by hand.
WATCHED_TEXT = ('docs/en', 'README.md', 'SUPPORT.md', 'LICENSE', 'mkdocs.yml',
                'deployment/welcome.md', '.github/ISSUE_TEMPLATE')
BANNED_PATTERNS = [
    # art made by hand
    r'(?<![A-Za-z])drawn(?![A-Za-z])',
    r'(?<![A-Za-z])painted(?![A-Za-z])',
    r'(?<![A-Za-z])hand[- ]?drawn(?![A-Za-z])',
    r'(?<![A-Za-z])hand[- ]?painted(?![A-Za-z])',
    # generation tools and models
    r'(?<![A-Za-z])AI(?![A-Za-z])',
    r'(?<![A-Za-z])ai(?![A-Za-z])',
    r'artificial intelligence',
    r'machine learning',
    r'(?<![A-Za-z])LLMs?(?![A-Za-z])',
    r'(?<![A-Za-z])GPTs?(?![A-Za-z])',
    r'(?<![A-Za-z])chatgpt(?![A-Za-z])',
    r'(?<![A-Za-z])copilot(?![A-Za-z])',
    r'(?<![A-Za-z])claude(?![A-Za-z])',
    r'(?<![A-Za-z])gemini(?![A-Za-z])',
    r'(?<![A-Za-z])llama(?![A-Za-z])',
    r'(?<![A-Za-z])mistral(?![A-Za-z])',
    r'(?<![A-Za-z])vibe(?![A-Za-z])',
    r'(?<![A-Za-z])cursor(?![A-Za-z])',
    r'midjourney',
    r'dall[- ]?e\b',
    r'stable diffusion',
    r'image generator',
    r'text[- ]to[- ]image',
    # other games
    r'minecraft', r'roblox', r'fortnite', r'among us', r'stardew', r'hollow knight',
    r'celeste', r'dead cells', r'(?<![A-Za-z])hades(?![A-Za-z])', r'cuphead',
    r'zelda', r'pok[eé]mon', r'(?<![A-Za-z])mario(?![A-Za-z])', r'(?<![A-Za-z])sonic(?![A-Za-z])',
    r'terraria', r'undertale', r'vampire survivors', r'league of legends', r'valorant',
    r'overwatch', r'(?<![A-Za-z])dota(?![A-Za-z])', r'genshin', r'world of warcraft',
    r'diablo', r'final fantasy', r'apex legends', r'counter[- ]strike', r'elden ring',
    r'dark souls', r'punishing', r'nikke',
    # other companies and their products
    r'photoshop', r'illustrator', r'after effects', r'aseprite', r'(?<![A-Za-z])krita(?![A-Za-z])',
    r'procreate', r'(?<![A-Za-z])figma(?![A-Za-z])', r'(?<![A-Za-z])spine(?![A-Za-z])',
    r'dotween', r'(?<![A-Za-z])godot(?![A-Za-z])', r'gamemaker', r'game maker',
    r'(?<![A-Za-z])construct(?![A-Za-z])', r'rpg maker', r'pixel[- ]vfx[- ]maker',
    r'pixel legion', r'pixel dungeon', r'unit maker', r'deckbuilder', r'(?<![A-Za-z])spum(?![A-Za-z])',
]
BANNED = [(pattern, re.compile(pattern, re.IGNORECASE)) for pattern in BANNED_PATTERNS]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        for name in ('href', 'src'):
            if attrs.get(name):
                self.links.append(attrs[name])


def collect(root):
    actual = set()
    problems = []
    def visit(folder):
        for path in folder.iterdir():
            if path.is_symlink() or path.is_junction():
                problems.append(f'Linked path: {path.relative_to(root)}')
            elif path.is_dir():
                if not ((folder == root and path.name in IGNORED) or
                        (path.name == '__pycache__' and not path.is_relative_to(root / 'docs'))):
                    visit(path)
            else:
                actual.add(path.relative_to(root).as_posix())
    visit(root)
    return actual, problems


def check_source(root=ROOT):
    actual, problems = collect(root)
    allowed = PUBLIC_FILES | OPTIONAL_PUBLIC_FILES
    problems += [f'Unexpected public file: {p}' for p in sorted(actual - allowed)]
    problems += [f'Missing public file: {p}' for p in sorted(PUBLIC_FILES - actual)]
    # Only the published files are read for private paths; the optional ones stay local.
    for relative in sorted(actual & PUBLIC_FILES):
        path = root / relative
        if path.suffix == '.png':
            if path.read_bytes()[:8] != b'\x89PNG\r\n\x1a\n':
                problems.append(f'Invalid PNG: {relative}')
            continue
        source = path.read_text(encoding='utf-8')
        if re.search(r'(?<![A-Za-z])[A-Za-z]:[\\/]|file:/{3}|-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{20,}', source):
            problems.append(f'Private path or credential pattern: {relative}')
    if problems:
        raise ValueError('\n'.join(problems))
    print(f'Public file audit passed: {len(actual)} allowed files; no product source, assets, packages or fonts.')


def watched_files(root=ROOT):
    files = []
    for entry in WATCHED_TEXT:
        path = root / entry
        if path.is_file():
            files.append(path)
        elif path.is_dir():
            files.extend(p for p in sorted(path.rglob('*')) if p.is_file() and p.suffix in {'.md', '.yml', '.css', '.html'})
    return files


def check_wording(root=ROOT):
    problems = []
    for path in watched_files(root):
        relative = path.relative_to(root).as_posix()
        for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), start=1):
            for pattern, regex in BANNED:
                for match in regex.finditer(line):
                    problems.append(f'{relative}:{number}: forbidden wording "{match.group(0)}" ({pattern})')
    if problems:
        raise ValueError('\n'.join(problems))
    print(f'Wording audit passed: {len(watched_files(root))} public files; no tool, game or hand-made wording.')


def check_site(site):
    pages = {}
    problems = []
    for path in site.rglob('*.html'):
        page = Page()
        page.feed(path.read_text(encoding='utf-8'))
        pages[path.resolve()] = page
    if not pages:
        raise ValueError('No generated HTML pages found.')
    for path, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            decoded = unquote(url.path)
            if decoded.startswith('/'):
                decoded = decoded.removeprefix('/cartoon-vfx-maker-doc/')
                target = (site / decoded.lstrip('/')).resolve()
            else:
                target = (path.parent / decoded).resolve() if decoded else path
            if target.is_dir():
                target /= 'index.html'
            if not target.is_relative_to(site) or not target.exists():
                problems.append(f'{path.relative_to(site)} -> missing {link}')
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                problems.append(f'{path.relative_to(site)} -> missing anchor {link}')
    if problems:
        raise ValueError('\n'.join(problems[:50]))
    print(f'Content check passed: {len(pages)} HTML pages; local links and anchors valid.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--site', type=Path)
    args = parser.parse_args()
    check_source()
    check_wording()
    if args.site:
        check_site(args.site.resolve())
