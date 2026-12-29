import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'plugins/rogemar-agent-toolkit/skills'
INDEX = SKILLS / 'workflow-orchestrator/references/skill-routing.json'
PENDING = set()


class MomentTests(unittest.TestCase):
    def test_each_moment_has_one_owner(self):
        if json.loads((ROOT / 'catalog/skills.yaml').read_text())['package'].get('distribution_selection'):
            self.skipTest('selected archive omits some owners')
        routes = json.loads(INDEX.read_text())['skills']
        triggers = {name: re.sub(r'Not for [^.]*\.', '', route['trigger']).lower()
                    for name, route in routes.items() if route['activation'] == 'conditional'}  # explicit-only never starts itself
        rows = [[cell.strip() for cell in line.strip('|').split('|')]
                for line in (ROOT / 'docs/MOMENTS.md').read_text().splitlines()
                if line.startswith('| ') and '`' in line]
        self.assertGreaterEqual(len(rows), 14)
        for moment, owner, phrases, defers in rows:
            owner = owner.strip('`')
            expected = [] if owner in PENDING and owner not in routes else [owner]
            for phrase in phrases.split('<br>'):
                with self.subTest(moment, phrase=phrase):
                    self.assertEqual([n for n, t in triggers.items() if phrase.lower() in t], expected)
            for path, line in re.findall(r'`([^`]+):(\d+)`', defers):
                with self.subTest(moment, defers=f'{path}:{line}'):
                    self.assertIn(owner, (SKILLS / path).read_text().splitlines()[int(line) - 1])


if __name__ == '__main__':
    unittest.main()
