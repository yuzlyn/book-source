"""Run python3 build.py after editing any subscription. No network access needed."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sources = {}
for path in sorted(ROOT.glob('*.json')):
    if path.name == 'all.json':
        continue
    data = json.loads(path.read_text(encoding='utf-8'))
    for rule in data if isinstance(data, list) else [data]:
        key = rule.get('baseUrl') or rule.get('bookSourceUrl') or rule.get('opdsUrl')
        if not key or not key.startswith('https://'):
            raise ValueError(f'Invalid URL in {path.name}')
        if key in sources and sources[key] != rule:
            raise ValueError(f'Conflicting rules for {key}')
        sources[key] = rule

(ROOT / 'all.json').write_text(json.dumps(list(sources.values()), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'{len(sources)} sources')
