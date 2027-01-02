"""Generation identity, native support and preserved explicit legacy choices."""
import copy
import json
from pathlib import Path
import unittest
from unittest.mock import patch
from test_forge import router as r


class GenerationTests(unittest.TestCase):
    def request(self, model, effort='xhigh', mode='default', role='how-explorer'):
        return {'mode': mode, 'role': role, 'parent': {'model': model, 'effort': effort},
                'task_reason': 'bounded source inspection',
                'catalog': [{'model': m, 'efforts': c['supported_efforts']}
                            for m, c in r.ROUTING_CATALOG['models'].items()]}

    def test_vendored_evidence_omits_runtime_session_metadata(self):
        def check(record):
            self.assertTrue({'session_id', 'session_sha256'}.isdisjoint(record))
            return record
        references = Path(r.__file__).resolve().parents[1] / 'references'
        for path in references.glob('*.json'):
            json.loads(path.read_text(), object_hook=check)

    def test_named_pools_and_targets_are_exact(self):
        A, S, T, L = 'gpt-6.3-astra', 'gpt-6.2-sol', 'gpt-6.1-terra', 'gpt-6-luna'
        table = {  # Version 3 table: lead, hardest, core, routine, chores.
            'peak': [(A, 'xhigh'), (A, 'xhigh'), (A, 'high'), (A, 'medium'), (T, 'medium')],
            'balanced': [(A, 'high'), (A, 'high'), (A, 'medium'), (S, 'high'), (T, 'medium')],
            'lean': [(A, 'medium'), (A, 'high'), (S, 'high'), (S, 'medium'), (T, 'low')],
            'economy': [(S, 'high'), (S, 'xhigh'), (S, 'medium'), (T, 'high'), (T, 'low')]}
        names = ('lead', 'hardest', 'core', 'routine', 'chores')
        for mode, rows in table.items():
            levels = r.ROUTING_CATALOG['difficulty_levels'][mode]
            self.assertEqual(levels, {n: {'model': m, 'effort': e} for n, (m, e) in zip(names, rows)})
            self.assertEqual(r.ROUTING_CATALOG['parent_targets'][mode], levels['lead'])
            for row in levels.values():
                self.assertIn(row['effort'], r.MODE_PROFILES[mode][row['model']])
        self.assertEqual(set(r.MODE_PROFILES['economy']), {S, T, L})
        self.assertEqual(set(r.MODE_PROFILES['peak']), {A, S, T, L})
        # No retired model may be assigned anywhere in a named mode.
        assigned = [p for mode in table for p in r.ROLE_PROFILES[mode].values()]
        assigned += [g[m] for g in r.ROUTING_CATALOG['groups'].values() for m in table]
        assigned += list(r.ROUTING_CATALOG['parent_targets'].values())
        self.assertFalse({p['model'] for p in assigned} & r.RETIRED)
        self.assertFalse(set().union(*map(set, r.MODE_PROFILES.values())) & r.RETIRED)
        self.assertEqual(r.RETIRED, {'gpt-5.6-luna', 'gpt-5.6-terra', 'gpt-5.6-sol', 'gpt-6-sol', 'gpt-6.1-sol', 'gpt-6-astra'})
        measured = {'reflect-tooling', 'status-monitor', 'findings-consolidator', 'learning-curator'}
        for mode in table:
            for role in measured:
                self.assertEqual(r.ROLE_PROFILES[mode][role], {'model': L, 'effort': 'low'})
            for role, level in r.ROLE_LEVELS.items():
                if role not in measured:
                    self.assertEqual(r.ROLE_PROFILES[mode][role], r.ROUTING_CATALOG['difficulty_levels'][mode][level], (mode, role))
        for role in r.ROUTING_CATALOG['consequential_roles']:
            self.assertEqual(r.ROLE_LEVELS[role], 'hardest')
        self.assertLess(r.MODEL_RANK['gpt-6-luna'], r.MODEL_RANK['gpt-6.1-terra'])
        self.assertLess(r.MODEL_RANK['gpt-6.1-terra'], r.MODEL_RANK['gpt-6.2-sol'])
        self.assertLess(r.MODEL_RANK['gpt-6.2-sol'], r.MODEL_RANK['gpt-6.3-astra'])

    def test_exact_default_preserves_generations_and_legacy_profiles(self):
        for model, config in r.ROUTING_CATALOG['models'].items():
            for level in config['supported_efforts']:
                q = self.request(model, level)
                if config['preset_retired']:
                    self.assertEqual(r.resolve(q)['status'], 'blocked')
                    continue
                self.assertEqual(r.resolve(q)['expected_from_config'], q['parent'])
                other = 'gpt-6.2-sol' if model != 'gpt-6.2-sol' else 'gpt-6.3-astra'
                q['candidates'] = [{'model': other, 'effort': level, 'reason': 'successor'}]
                self.assertEqual(r.resolve(q)['status'], 'blocked')
        # A model outside the four current ones is never assigned, even as an exact Default.
        q = self.request('gpt-5.5')
        q['catalog'].append({'model': 'gpt-5.5', 'efforts': ['low', 'medium', 'high', 'xhigh']})
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        q.update(role='parent-coordinator', target='parent')
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        q = self.request('gpt-6.2-sol'); q['default_profile'] = {'model': 'gpt-5.6-sol', 'effort': 'high'}
        self.assertEqual(r.resolve(q)['status'], 'blocked')  # checked before any parent question

    def test_sol_successor_uses_provisional_parent_without_relabeling_evidence(self):
        # Research-based defaults are provisional; no old record relabels the new generation.
        for mode in ('peak', 'balanced'):
            parent = r.ROUTING_CATALOG['parent_targets'][mode]
            for role in ('bug-fix', 'perf-issue', 'ui-designer', 'validation-runner'):
                result = r.resolve(self.request(parent['model'], parent['effort'], mode, role))
                self.assertEqual(result['status'], 'ready', result)
                self.assertEqual(result['expected_from_config'], r.ROLE_PROFILES[mode][role])
                self.assertIsNone(result['qualification_id'])
                self.assertEqual(result['quality_status'], 'research-default-provisional')
        new_generations = {'gpt-6.1-sol', 'gpt-6.2-sol', 'gpt-6.3-astra', 'gpt-6.1-terra'}
        for records in r.ROUTING_CATALOG['qualified_profiles'].values():
            self.assertFalse(any(p['model'] in new_generations for p in records))
        q = self.request('gpt-6.3-astra', 'high', mode='balanced', role='bug-fix')
        q['candidates'] = [{'model': 'gpt-6.2-sol', 'effort': 'high', 'reason': 'new generation'}]
        result = r.resolve(q)
        self.assertEqual(result['status'], 'ready')
        self.assertEqual(result['quality_status'], 'alternate-profile-provisional')

    def test_retired_sol_is_exact_default_only_not_an_active_consultant(self):
        for retired in ('gpt-6-sol', 'gpt-6.1-sol', 'gpt-5.6-sol', 'gpt-6-astra'):
            self.assertTrue(r.ROUTING_CATALOG['models'][retired]['preset_retired'])
        self.assertEqual(r.resolve(self.request('gpt-6-sol'))['status'], 'blocked')
        q = self.request('gpt-6.2-sol', mode='balanced', role='hardest-tasks')
        q.update(candidates=[{'model': 'gpt-6-sol', 'effort': 'max', 'reason': 'old consultant'}],
                 implementation=True, difficult_task=True, evidence_contract='notes-store',
                 exception_evidence_id='v6-routine-hardest-tasks-gpt-6-sol-max',
                 exception_reason='Old evidence must not retain a retired preset route')
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        q['candidates'][0]['model'] = 'gpt-6.2-sol'
        self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_missing_successor_does_not_silently_substitute_old_sol(self):
        q = self.request('gpt-6.2-sol', mode='balanced')  # a missing lead does not block a named-mode helper
        q['catalog'] = [p for p in q['catalog'] if p['model'] != 'gpt-6.2-sol']
        self.assertEqual(r.resolve(q)['status'], 'ready')
        self.assertEqual(r.resolve({**q, 'mode': 'default'})['status'], 'blocked')
        q = self.request('gpt-6.3-astra', 'high', mode='balanced')  # how-explorer is Core: Astra / medium
        q['catalog'] = [p for p in q['catalog'] if p['model'] != 'gpt-6.3-astra']
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        for old in ('gpt-6-sol', 'gpt-6.1-sol'):
            result = r.resolve(self.request(old, mode='balanced'))
            self.assertEqual(result['status'], 'ready')
            self.assertEqual(result['expected_from_config'], r.ROLE_PROFILES['balanced']['how-explorer'])
            self.assertEqual(result['parent_adaptation']['desired']['model'], 'gpt-6.3-astra')
            self.assertTrue(result['parent_adaptation']['change_needed'])

    def test_luna_ultra_rejected_even_with_overbroad_runtime_fixture(self):
        q = self.request('gpt-6-luna', 'ultra')
        for item in q['catalog']:
            item['efforts'] = list(r.EFFORT_RANK)
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        q['parent']['effort'] = 'max'
        self.assertEqual(r.resolve(q)['status'], 'ready')

    def test_legacy_preferences_are_preserved_not_translated(self):
        prefs = {'schema_version': 3, 'policy': 'adaptive', 'parent_policy': 'mode-adaptive',
                 'active_mode': 'balanced', 'default_profile': {'model': 'gpt-5.6-terra', 'effort': 'max'},
                 'roles': {'how-explorer': {'preferred_models': ['gpt-5.6-luna'], 'effort_hint': 'low'}}}
        self.assertEqual(r.migrate_preferences(prefs), prefs)
        result = r.resolve({**self.request('gpt-6.2-sol', mode='balanced'), 'preferences': prefs})
        self.assertEqual(result['status'], 'blocked')
        self.assertEqual(result['rejected'][0]['candidate']['model'], 'gpt-5.6-luna')
        self.assertTrue(any('normal pool' in reason for reason in result['rejected'][0]['reasons']))
        self.assertEqual(r.normalize_mode('sprint'), 'economy')
        self.assertEqual(r.normalize_mode('budget'), 'lean')

    def test_explicit_legacy_limit_is_not_upgraded(self):
        q = self.request('gpt-6.2-sol', mode='balanced', role='architect-runners')
        q['limits'] = {'model': 'gpt-5.6-sol'}
        result = r.resolve(q)
        self.assertEqual(result['status'], 'blocked')
        self.assertIn('explicit model limit', result['rejected'][0]['reasons'])

    def test_qualification_cannot_transfer_generation_or_contract(self):
        p = {'model': 'gpt-5.6-sol', 'effort': 'high'}
        record = {**p, 'status': 'verified', 'evidence_id': 'fixture-only', 'executable': True,
                  'evidence_contract': 'notes-store',
                  'validation': [{'assignment_id': str(i), 'repetition': i, 'packet_sha256': 'packet',
                                  'profile': p, 'profile_verified': True, 'passed': True} for i in (1, 2)]}
        record['coding_validation'] = copy.deepcopy(record['validation'])
        with patch.dict(r.ROUTING_CATALOG['qualified_profiles'], {'ui-designer': [record]}):
            self.assertIsNone(r.qualification('ui-designer', {'model': 'gpt-6.2-sol', 'effort': 'high'}, True))
            q = self.request('gpt-6.2-sol', mode='balanced', role='ui-designer')
            q.update(implementation=True, evidence_contract='note-editor-ui',
                     candidates=[{**p, 'reason': 'fixture'}])
            self.assertEqual(r.resolve(q)['status'], 'blocked')
            record['model'] = 'gpt-6.2-sol'
            self.assertFalse(r.paired(record))
        # Contract guard on an in-pool profile: database evidence cannot label UI work as qualified.
        s = {'model': 'gpt-6.2-sol', 'effort': 'high'}
        in_pool = {**copy.deepcopy(record), **s}
        for key in ('validation', 'coding_validation'):
            for trial in in_pool[key]:
                trial['profile'] = dict(s)
        self.assertTrue(r.paired(in_pool))
        q = self.request('gpt-6.2-sol', mode='balanced', role='ui-designer')
        q.update(implementation=True, evidence_contract='note-editor-ui',
                 candidates=[{**s, 'reason': 'fixture'}])
        with patch.dict(r.ROUTING_CATALOG['qualified_profiles'], {'ui-designer': [in_pool]}):
            result = r.resolve(q)
            self.assertEqual(result['status'], 'ready')
            self.assertIsNone(result['qualification_id'])
            in_pool['evidence_contract'] = 'note-editor-ui'
            result = r.resolve(q)
            self.assertEqual(result['qualification_id'], 'fixture-only')
            self.assertEqual(result['quality_status'], 'qualified-for-tested-contract')

    def test_review_support_uses_catalogue_owned_profile(self):
        p = {'model': 'gpt-6-luna', 'effort': 'low'}
        record = {**p, 'status': 'verified', 'evidence_id': 'support-fixture-only',
                  'validation': [{'assignment_id': str(i), 'repetition': i, 'packet_sha256': 'support',
                                  'profile': p, 'profile_verified': True, 'passed': True} for i in (1, 2)]}
        q = self.request('gpt-6.2-sol', mode='balanced', role='status-monitor')
        q['candidates'] = [{**p, 'reason': 'Clerical status only'}]
        with patch.dict(r.ROUTING_CATALOG['qualified_profiles'], {'status-monitor': [record]}):
            self.assertEqual(r.resolve(q)['status'], 'ready')
            with patch.dict(r.ROUTING_CATALOG, {'review_support_models': ['gpt-5.6-luna']}):
                self.assertEqual(r.resolve(q)['status'], 'blocked')
            for flag in ('consequential', 'implementation'):
                self.assertEqual(r.resolve({**q, flag: True})['status'], 'blocked')

    def test_every_active_consultant_resolves_with_its_declared_scope(self):
        for mode, roles in r.ROUTING_CATALOG['exceptions'].items():
            parent = r.ROUTING_CATALOG['parent_targets'][mode]
            for role, records in roles.items():
                for ex in records:
                    with self.subTest(mode=mode, role=role, evidence=ex['evidence_id']):
                        profile = {k: ex[k] for k in ('model', 'effort')}
                        failures = [f for f in r.ROUTING_CATALOG['known_failures'].get(role, [])
                                    if f['profile'] == profile and not f.get('coding_only')]
                        self.assertEqual(failures, [], 'Known defects cannot qualify active consultants')
                        read_only = ex.get('allowed_assignment') == 'read-only-consultation'
                        q = self.request(parent['model'], parent['effort'], mode, role)
                        q.update(candidates=[{**profile, 'reason': 'Bounded consultant for an unmet contract'}],
                                 difficult_task=True, exception_reason='Parent needs independent retry-concurrency advice',
                                 exception_evidence_id=ex['evidence_id'], evidence_contract=ex['evidence_contract'],
                                 implementation=not read_only)
                        result = r.resolve(q)
                        if profile['model'] in r.RETIRED:  # history only; never assigned
                            self.assertEqual(result['status'], 'blocked')
                            continue
                        self.assertEqual(result['status'], 'ready', result)
                        self.assertTrue(result['exception_applied'])
                        if read_only:
                            denied = r.resolve({**q, 'implementation': True})
                            self.assertEqual(denied['status'], 'blocked')

    def test_failed_legacy_hard_task_exception_is_retired(self):
        q = self.request('gpt-6.2-sol', 'medium', 'economy', 'hardest-tasks')
        q.update(candidates=[{'model': 'gpt-5.6-sol', 'effort': 'xhigh', 'reason': 'Legacy consultant'}],
                 implementation=True, difficult_task=True, evidence_contract='notes-store',
                 exception_evidence_id='v4-hardest-tasks-gpt-5.6-sol-xhigh',
                 exception_reason='Need safe legacy-note preservation')
        self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_new_parent_generation_invalidates_old_fallback_choice(self):
        # Named modes ignore a stale parent choice: helpers follow the table.
        q = self.request('gpt-6-astra', mode='balanced', role='architect-runners')
        q['parent_fallback'] = {'mode': 'balanced', 'actual': q['parent'],
                                'desired': {'model': 'gpt-5.6-sol', 'effort': 'xhigh'}, 'accepted': True}
        result = r.resolve(q)
        self.assertEqual(result['status'], 'ready')
        self.assertEqual(result['expected_from_config'], r.ROUTING_CATALOG['difficulty_levels']['balanced']['hardest'])
        self.assertEqual(result['parent_adaptation']['desired']['model'], 'gpt-6.3-astra')
        self.assertFalse(result['parent_adaptation']['runtime_switch_performed'])

if __name__ == '__main__':
    unittest.main()
