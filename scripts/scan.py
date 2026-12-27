#!/usr/bin/env python3
"""List UI slop in a codebase. Standard library only.

    python3 scan.py <folder> [--strict]

Findings are hints to look at, not verdicts. --strict exits 1 if there are any.
"""
import re
import sys
from collections import Counter
from pathlib import Path

STYLES = {'.css', '.scss', '.less'}
MARKUP = {'.html', '.htm', '.jinja', '.jsx', '.tsx', '.vue', '.svelte', '.astro', '.erb', '.php'}
SKIP = {'node_modules', '.git', 'dist', 'build', 'vendor', '.next', '.venv', 'venv', 'coverage'}

# name -> pattern. CSS and Tailwind spellings of the same thing together.
RULES = {
    'gradient or glow (rule 1)': r'(?:linear|conic)-gradient\(|radial-gradient\((?:circle|ellipse)|bg-(?:gradient|linear)-to-|\bblur-(?:2xl|3xl)\b',
    'colored left border (rule 2)': r'border-left(?:-width)?:\s*[2-9]px|\bborder-l-(?:2|4|8)\b',
    'eyebrow label (rule 3)': r'class(?:Name)?="[^"]*\beyebrow\b|\buppercase\b[^"\n]*\btracking-|\btracking-[^"\n]*\buppercase\b',
    'emoji or typed symbol (rule 6)': '[\U0001F300-\U0001FAFF\u2605\u2713\u2714\u2715\u2716\u26A0\u26A1\u2728]',
    'sparkles icon (rule 64)': r'<Sparkles?(?:Icon)?\b|\b(?:lucide|icon|fa|bi|ph|tabler|heroicons?)[\w:-]*[-:]sparkles?\b',
    'pulsing element (rule 7)': r'\banimate-ping\b|^(?![^\n]*skeleton)[^\n]*\banimate-pulse\b|animation:(?=[^;}]*\b(?:pulse|ping)\b)(?=[^;}]*\binfinite\b)(?![^;}]*skeleton)|animation-name:[^;}]*\b(?:pulse|ping)\b',
    'marketing copy (rule 9)': r'(?i)\b(?:seamless(?:ly)?|supercharge|effortless(?:ly)?|powered by ai|unlock the power|next-level|cutting-edge|game-chang(?:ing|er)|elevate your)\b',
    'vague button (rule 24)': r'(?i)<button\b[^>]*>\s*(?:ok|submit|click here|go|yes|no)\s*</button>',
}
# what -> (pattern for the values, most that should be in use)
SCALES = {
    'corner radii (rule 15)': (r'border-radius:\s*(?!inherit|0\b)([^;}"\n]+)|\b(rounded(?:-(?:sm|md|lg|xl|2xl|3xl|full|\[[^\]]+\]))?)(?=[\s"])', 5),
    'gaps (rule 11)': (r'(?<![\w-])gap:\s*([^;}"\n]+)|\b(gap-(?:\d+(?:\.5)?|\[[^\]]+\]))(?=[\s"])', 6),
    'text sizes (rule 17)': (r'font-size:\s*([^;}"\n]+)|\b(text-(?:xs|sm|base|lg|\d?xl|\[\d[^\]]*\]))(?=[\s"])', 8),
}
COMMENTS = re.compile(r'/\*.*?\*/|<!--.*?-->|\{#.*?#\}', re.S)


def blank(match):
    """Drop a comment but keep its newlines, so line numbers stay right."""
    return '\n' * match[0].count('\n')


def main(folder, strict=False):
    root = Path(folder)
    if not root.exists():
        sys.exit(f'Not found: {root}')
    files = [root] if root.is_file() else sorted(
        f for f in root.rglob('*')
        if f.suffix in STYLES | MARKUP and '.min.' not in f.name
        and not SKIP & set(f.relative_to(root).parts))
    found, scales = {}, {name: Counter() for name in SCALES}
    for f in files:
        text = COMMENTS.sub(blank, f.read_text(encoding='utf-8', errors='replace'))
        for name, pattern in RULES.items():
            for m in re.finditer(pattern, text, re.M):
                found.setdefault(name, []).append(f'{f}:{text.count(chr(10), 0, m.start()) + 1}')
        for name, (pattern, _) in SCALES.items():
            for m in re.finditer(pattern, text):
                scales[name][(m[1] or m[2]).strip()] += 1

    css = ' '.join(f.read_text(encoding='utf-8', errors='replace') for f in files)
    if '@keyframes' in css and 'prefers-reduced-motion' not in css:
        found['motion without prefers-reduced-motion (rules 25-34)'] = [str(root)]

    print(f'{len(files)} files scanned\n')
    for name, places in found.items():
        print(f'{name}: {len(places)}')
        for place in places[:8]:
            print(f'  {place}')
        if len(places) > 8:
            print(f'  ... {len(places) - 8} more')
    over = 0
    for name, values in scales.items():
        limit = SCALES[name][1]
        over += len(values) > limit
        common = ', '.join(f'{v} x{n}' for v, n in values.most_common(10))
        print(f'{"TOO MANY " if len(values) > limit else ""}{name}: {len(values)} in use (aim for {limit} or fewer). {common}')
    if not found and not over:
        print('\nNothing found. Now measure the screens with measure-layout.js.')
    return 1 if strict and (found or over) else 0


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--strict']
    if len(args) != 1:
        sys.exit(__doc__)
    sys.exit(main(args[0], '--strict' in sys.argv))
