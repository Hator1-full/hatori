"""Hook PostToolUse (Edit/Write): JSON w studio/ musi się parsować; polskie teksty treści przechodzą copy_lint.
Czyta zdarzenie z stdin. Kod 2 = błąd widoczny dla Claude (trzeba poprawić)."""
import json, subprocess, sys
from pathlib import Path

ev = json.load(sys.stdin)
p = Path((ev.get('tool_input') or {}).get('file_path', ''))
if 'studio' not in p.parts or not p.exists():
    sys.exit(0)
if p.suffix == '.json':
    try:
        json.loads(p.read_text(encoding='utf-8'))
    except ValueError as e:
        print(f'{p}: niepoprawny JSON: {e}', file=sys.stderr); sys.exit(2)
if p.name in ('plan-30.json', 'campaigns.json', 'templates.md', 'copy-guide.md'):
    r = subprocess.run([sys.executable, str(Path(__file__).with_name('copy_lint.py')), str(p)], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout + r.stderr, file=sys.stderr); sys.exit(2)
