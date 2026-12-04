#!/usr/bin/env python3
"""Build a filtered Aniyomi index from an upstream extension repository."""
import json
import urllib.request
from pathlib import Path

UPSTREAM = 'https://raw.githubusercontent.com/yuzono/anime-repo/repo/index.min.json'
TARGETS = {
    'reanime': ['reanime'],
    'kotoplay': ['kotoplay', 'koto play'],
    'miruro': ['miruro'],
    'gotaku': ['gotaku'],
    'anipm': ['anipm', 'ani pm'],
}

def main():
    with urllib.request.urlopen(UPSTREAM, timeout=45) as response:
        items = json.load(response)
    if not isinstance(items, list):
        raise ValueError('Unexpected upstream index format; expected a list')
    selected = []
    matched = {key: [] for key in TARGETS}
    for item in items:
        if not isinstance(item, dict):
            continue
        # Match extension names and package names only; avoid unrelated descriptions.
        haystack = ' '.join(str(item.get(k, '')) for k in ('name', 'pkg', 'packageName')).lower()
        for target, aliases in TARGETS.items():
            if any(alias in haystack for alias in aliases):
                if item not in selected:
                    selected.append(item)
                matched[target].append(item.get('name', 'unnamed'))
                break
    Path('index.min.json').write_text(json.dumps(selected, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    Path('index.json').write_text(json.dumps(selected, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    Path('status.json').write_text(json.dumps({'upstream': UPSTREAM, 'matches': matched, 'missing': [k for k,v in matched.items() if not v]}, indent=2) + '\n', encoding='utf-8')
    print('Matched:', matched)
    print('Missing:', [k for k,v in matched.items() if not v])

if __name__ == '__main__':
    main()
