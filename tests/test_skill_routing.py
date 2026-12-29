import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest
import copy
import hashlib
import io
import tarfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'plugins/rogemar-agent-toolkit/skills'


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


ROUTING = module('routing_catalog_test', ROOT / 'scripts/routing_catalog.py')
SELECT = module('select_methods_test', SKILLS / 'workflow-orchestrator/scripts/select_methods.py')
METADATA = module('external_metadata_test', ROOT / 'scripts/external_metadata.py')


class SkillRoutingTests(unittest.TestCase):
    def setUp(self):
        self.index = ROUTING.expected_index(ROOT)

    def test_catalog_and_generated_index_agree(self):
        self.assertEqual(ROUTING.verify(ROOT), [])

    def test_automatic_instructions_do_not_invoke_explicit_only_skills(self):
        routes = self.index['skills']
        explicit = {name for name, route in routes.items() if route['activation'] == 'explicit-only'}
        documents = set()
        for route in routes.values():
            if route['activation'] != 'conditional' or route['kind'] == 'external':
                continue
            source = SKILLS / route['source'].split('#')[0]
            documents.add(source)
            documents.update(source.parent.glob('playbooks/*.md'))

        link_pattern = re.compile(r'(?:\]\(|`(?=(?:references|playbooks)/))([^`)#\s]+\.md)\b')
        frontier = documents.copy()
        for _ in range(2):
            linked = set()
            for source in frontier:
                for link in link_pattern.findall(source.read_text()):
                    path = (source.parent / link).resolve()
                    if path.is_relative_to(SKILLS) and path.name != 'SKILL.md' and path.is_file():
                        linked.add(path)
            frontier = linked - documents
            documents.update(frontier)

        # Match direct instructions and lists of skills, leaving file paths alone.
        skill = r'[`*$]*[\w-]+(?![\w/-]|\.\w)[`*]*'
        call = re.compile(r'\b(invoke|use|run|apply|activate|call|select|read|per|choose\b.*?\bwith)\s+'
                          rf'(?:the\s+)?(?:skill\s+)?({skill}(?:(?:,?\s+(?:and|or)|,)\s+{skill})*)', re.I)
        guarded = re.compile(r'\b(?:not for|do not|never|by name|explicit[- ]only|explicitly requested'
                             r'|only when the owner asks)\b', re.I)
        for path in sorted(documents):
            caller = path.relative_to(SKILLS).parts[0]
            text = re.sub(r'\[[^]]*\]\((?:\.\./)+([\w-]+)/SKILL\.md\)', r'`\1`', path.read_text())
            text = re.sub(r'\[([\w-]+)\]\([^)]+\.md\) skill\b', r'use `\1`', text)
            for clause in re.split(r'[.;!?]\s+|\n(?=[-*] |\n)', text):
                clause = ' '.join(clause.split())
                if guarded.search(clause):
                    continue
                # Principle lists and parenthetical calls also use bold short names.
                calls = call.findall(clause)
                for name in re.findall(r'\*\*([\w-]+)\*\*', clause):
                    if name.startswith('forge-principle-'):
                        calls.append(('apply', name))
                    elif path.parent.name in ('playbooks', 'principles'):
                        calls.append(('apply', 'forge-principle-' + name))
                for verb, targets in calls:
                    for token in re.findall(skill, targets):
                        name = token.strip('`*$')
                        if name not in explicit:
                            continue
                        # Some specialists expressly allow entry through a named orchestrator.
                        if verb.lower() == 'read' and f'entered via {caller} ' in routes[name]['trigger']:
                            continue
                        # Bare words like "correct" and "how" also name external skills.
                        if '-' in name or '$' in token or token.endswith(('`', '*')) or verb.lower() == 'invoke':
                            self.fail(f'{path.relative_to(SKILLS)} calls explicit-only skill {name}: {clause}')

    def test_reference_routes_reject_collisions_and_unsafe_paths(self):
        for change, error in (({'name': 'first'}, 'Duplicate'),
                              ({'name': 'last'}, 'Duplicate'),
                              ({'source': '../outside.md'}, 'unsafe reference route source'),
                              ({'required_resources': ['/outside']}, 'unsafe required resource')):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / 'catalog').mkdir()
                skills = [{'name': n, 'routing': {}} for n in ('first', 'last')]
                skills[0]['reference_routes'] = [
                    {'name': 'first/ref', 'source': 'ref.md', 'routing': {}, **change}]
                (root / 'catalog/skills.yaml').write_text(json.dumps({'vendored': skills, 'dependencies': {}}))
                with self.assertRaisesRegex(ValueError, error):
                    ROUTING.expected_index(root)

    def test_all_selected_methods_resolve_to_original_working_skills(self):
        names = [n for n in self.index['skills'] if n not in SELECT.ENTRIES and self.index['skills'][n].get('kind') != 'external']
        explicit = [n for n in names if self.index['skills'][n].get('activation') == 'explicit-only']
        result = SELECT.resolve(self.index, names, SKILLS, explicit=explicit)
        self.assertTrue(all(r['route'] == 'source' for r in result['methods']))
        self.assertFalse(result['grants_authority'])

    def test_each_entry_retains_its_own_execution_owner(self):
        for entry in SELECT.ENTRIES & self.index['skills'].keys():
            result = SELECT.resolve(self.index, [entry, 'create-plan'], SKILLS, entry=entry)
            self.assertEqual(result['entry'], entry)
            self.assertEqual(len(result['methods']), 2)
        with self.assertRaises(ValueError):
            SELECT.resolve(self.index, ['codex-forge', 'universal-forge'], SKILLS)
        with self.assertRaises(ValueError):
            SELECT.resolve(self.index, ['codex-forge'], SKILLS, entry='cursor-forge')

    def test_explicit_only_alias_is_not_implicitly_selected(self):
        if 'forge-bro' not in self.index['skills'] and (ROOT / 'release-selection.json').is_file():
            self.skipTest('Forge companions not selected in this distribution')
        self.assertEqual(self.index['skills']['forge-bro']['activation'], 'explicit-only')
        with self.assertRaisesRegex(ValueError, 'explicit invocation'):
            SELECT.resolve(self.index, ['forge-bro'], SKILLS)
        self.assertEqual(SELECT.resolve(self.index, ['forge-bro'], SKILLS,
                         explicit=['forge-bro'])['methods'][0]['route'], 'source')

    def test_explicit_only_and_automatic_forge_companions(self):
        explicit_only = ('forge-no-comments', 'forge-automate-me', 'forge-make-bot-ui')
        if not set((*explicit_only, 'forge-figure-it-out')).issubset(self.index['skills']):
            self.skipTest('Forge companions not selected in this distribution')
        with tempfile.TemporaryDirectory() as temporary:
            fallback_root = Path(temporary)
            fallback = fallback_root / 'engineering-playbooks/references/companion-methods.md'
            fallback.parent.mkdir(parents=True)
            fallback.write_text((SKILLS / 'engineering-playbooks/references/companion-methods.md').read_text())
            for name in explicit_only:
                self.assertEqual(self.index['skills'][name]['activation'], 'explicit-only')
                for root in (SKILLS, fallback_root):
                    with self.assertRaisesRegex(ValueError, 'explicit invocation'):
                        SELECT.resolve(self.index, [name], root)
                self.assertEqual(SELECT.resolve(self.index, [name], SKILLS, explicit=[name])['methods'][0]['route'], 'source')
                self.assertEqual(SELECT.resolve(self.index, [name], fallback_root, explicit=[name])['methods'][0]['route'], 'fallback')
            self.assertEqual(self.index['skills']['forge-figure-it-out']['activation'], 'conditional')
            self.assertEqual(SELECT.resolve(self.index, ['forge-figure-it-out'], SKILLS)['methods'][0]['route'], 'source')
            self.assertEqual(SELECT.resolve(self.index, ['forge-figure-it-out'], fallback_root)['methods'][0]['route'], 'fallback')

    def test_portable_fallback_and_missing_capability_are_distinct(self):
        if 'forge-how' not in self.index['skills']:
            self.skipTest('Native companion not selected in this distribution')
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            method = root / 'engineering-playbooks/references/companion-methods.md'
            method.parent.mkdir(parents=True)
            method.write_text('## How\nTrace relevant source.\n')
            result = SELECT.resolve(self.index, ['forge-how'], root, entry='universal-forge')
            self.assertEqual(result['methods'][0]['route'], 'fallback')
            method.unlink()
            result = SELECT.resolve(self.index, ['forge-how'], root, entry='universal-forge')
            self.assertEqual(result['methods'][0]['status'], 'unavailable')

    def test_unknown_methods_and_unsafe_resources_are_rejected(self):
        with self.assertRaises(ValueError):
            SELECT.resolve(self.index, ['invented-native-tool'], SKILLS)
        self.index['skills']['create-plan']['source'] = '../../outside.md'
        with self.assertRaises(ValueError):
            SELECT.resolve(self.index, ['create-plan'], SKILLS)

    def test_unrelated_skills_are_not_added_to_a_focused_selection(self):
        result = SELECT.resolve(self.index, ['create-plan', 'create-plan'], SKILLS)
        self.assertEqual([r['method'] for r in result['methods']], ['create-plan'])

    def test_distinct_external_routes_preserve_source_policy(self):
        routes=self.index['skills']
        self.assertNotEqual(routes['convex-backup']['trigger'],routes['convex-auth']['trigger'])
        self.assertEqual(routes['interrogate']['activation'],'explicit-only')
        with self.assertRaisesRegex(ValueError,'explicit invocation'):
            SELECT.resolve(self.index,['interrogate'],SKILLS)
        for name,route in routes.items():
            if route.get('kind')=='external':
                self.assertRegex(route['source_sha256'],r'^[0-9a-f]{64}$')

    def test_changed_pin_or_missing_member_rejects_stale_metadata(self):
        catalog=json.loads((ROOT/'catalog/skills.yaml').read_text())
        for mutation in ('pin','member','resource'):
            changed=copy.deepcopy(catalog)
            recipe=changed['dependencies']['coderabbit']['auto_install']
            if mutation=='pin': recipe['commit']='0'*40
            if mutation=='member': recipe['metadata']['skills'].pop('coderabbit-autofix')
            if mutation=='resource': recipe['metadata']['skills']['coderabbit-autofix']['required_resources']=['../outside']
            with tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);(root/'catalog').mkdir()
                (root/'catalog/skills.yaml').write_text(json.dumps(changed))
                with self.assertRaises(ValueError): ROUTING.expected_index(root)

    def test_external_updates_keep_install_and_feedback_limits(self):
        routes = self.index['skills']
        self.assertEqual({n for n, r in routes.items() if r.get('dependency') == 'coderabbit'},
                         {'coderabbit-review', 'coderabbit-autofix'})
        self.assertTrue({'expo-skill-feedback', 'expo-mascot', 'ponytail-task-to-pr'}.isdisjoint(routes))
        for name, route in routes.items():
            if route.get('dependency') == 'expo':
                self.assertIn('explicit owner request and authorized data scope', route['boundary'], name)

    def test_reviewed_override_cannot_relax_source_invocation_policy(self):
        catalog=json.loads((ROOT/'catalog/skills.yaml').read_text())
        catalog['dependencies']['pstack']['auto_install']['routing_overrides']={
            'interrogate':{'activation':'conditional','reason':'invalid relaxation'}}
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'catalog').mkdir()
            (root/'catalog/skills.yaml').write_text(json.dumps(catalog))
            with self.assertRaisesRegex(ValueError,'cannot relax'):
                ROUTING.expected_index(root)

    def test_metadata_reads_pinned_instructions_and_resources_without_execution(self):
        data=b'---\nname: example\ndescription:\n  Inspect a scoped fixture.\n  Preserve its evidence.\ndisable-model-invocation: true # require explicit invocation\n---\nRead refs/check.md'
        archive=io.BytesIO()
        with tarfile.open(fileobj=archive,mode='w') as tar:
            for path,body in [('SKILL.md',data),('refs/check.md',b'evidence')]:
                info=tarfile.TarInfo(path);info.size=len(body);tar.addfile(info,io.BytesIO(body))
        recipe={'commit':'1'*40,'skills':{'example':'.'}}
        with patch.object(METADATA,'git',side_effect=[b'1'*40+b'\n',archive.getvalue()]) as git:
            result=METADATA.extract(recipe,Path('/fixture'))
        row=result['skills']['example']
        self.assertEqual(row['description'],'Inspect a scoped fixture. Preserve its evidence.')
        self.assertEqual(row['activation'],'explicit-only')
        self.assertEqual(row['required_resources'],['refs/check.md'])
        self.assertEqual(row['skill_sha256'],hashlib.sha256(data).hexdigest())
        self.assertEqual(git.call_count,2)
        self.assertEqual(git.call_args.args[1],'archive')


if __name__ == '__main__':
    unittest.main()
