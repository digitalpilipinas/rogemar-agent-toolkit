"""Routing decisions, migrations and native boundaries; no model calls."""
import copy
from contextlib import contextmanager
import json
from pathlib import Path
import tempfile
import subprocess
import sys
import unittest
from test_forge import router as r


class ModeTests(unittest.TestCase):
    def request(self, mode='balanced', role='feature'):
        return {'parent': dict(r.ROUTING_CATALOG['parent_targets'].get(mode, {'model': 'gpt-6.2-sol', 'effort': 'xhigh'})),
                'mode': mode, 'role': role, 'task_reason': 'bounded task fits recorded contract',
                'evidence_contract': 'note-editor-ui' if role in ('ui-designer', 'ux-flow-designer', 'interaction-designer') else 'notes-store',
                'catalog': [{'model': m, 'efforts': list(r.EFFORT_RANK)} for m in r.MODEL_RANK]}

    @contextmanager
    def qualified_fixture(self, role, model='gpt-6.2-sol', effort='medium', executable=False, exception_mode=None):
        """Synthetic unit proof only; never saved to the actual catalogue."""
        original = copy.deepcopy(r.ROUTING_CATALOG)
        p = {'model': model, 'effort': effort}
        proof = [{'assignment_id': 'unit-'+str(i), 'repetition': i, 'passed': True,
                  'profile_verified': True, 'profile': p, 'packet_sha256': 'unit-packet'} for i in (1, 2)]
        record = {**p, 'status': 'verified', 'evidence_id': 'unit-proof', 'validation': proof,
                  'executable': executable, 'coding_validation': copy.deepcopy(proof) if executable else [],
                  'evidence_contract': 'notes-store', 'scope': 'synthetic unit policy fixture'}
        r.ROUTING_CATALOG['qualified_profiles'].setdefault(role, []).insert(0, record)
        if exception_mode:
            r.ROUTING_CATALOG['exceptions'].setdefault(exception_mode, {})[role] = [record]
        try:
            yield record
        finally:
            r.ROUTING_CATALOG = original

    # Independent copy of the approved role grouping (Claude/AGY tables), not read from the catalogue.
    GROUP_LEVEL = {'coordination': 'lead', 'engineering': 'core', 'design': 'core', 'verification': 'routine',
                   'review': 'hardest', 'operations-learning': 'chores'}
    ROLE_LEVEL = {'findings-consolidator': 'chores', 'why-synthesizer': 'core', 'reflect-synthesizer': 'routine',
                  'perf-issue': 'hardest', 'hillclimb': 'hardest', 'hardest-tasks': 'hardest', 'why-investigators': 'hardest',
                  'how-explainer': 'routine', 'reflect-tooling': 'chores', 'architect-runners': 'hardest',
                  'reflect-divergent': 'routine', 'accessibility-reviewer': 'routine', 'scope-reviewer': 'core'}
    MEASURED_LUNA = {'reflect-tooling', 'status-monitor', 'findings-consolidator', 'learning-curator'}

    def expected_default(self, mode, role):
        if role in self.MEASURED_LUNA: return {'model': 'gpt-6-luna', 'effort': 'low'}
        contract = r.ROLE_CONTRACTS[role]
        level = 'lead' if contract['assignment'] == 'main-owned' else self.ROLE_LEVEL.get(role, self.GROUP_LEVEL[contract['group']])
        return r.ROUTING_CATALOG['difficulty_levels'][mode][level]

    def test_role_levels_match_independent_grouping(self):
        for mode in r.ROUTING_CATALOG['parent_targets']:
            for role in r.ROLES:
                self.assertEqual(r.ROLE_PROFILES[mode][role], self.expected_default(mode, role), (mode, role))

    def test_all_roles_in_each_mode(self):
        # Helpers follow the mode table whatever lead was launched.
        for mode in r.MODE_PROFILES:
            for parent in (None, {'model': 'gpt-6.1-terra', 'effort': 'low'}, {'model': 'gpt-6.3-astra', 'effort': 'xhigh'}):
                for role in r.ROLES:
                    q = self.request(mode, role)
                    if parent and mode != 'default': q['parent'] = dict(parent)
                    if role in r.MAIN_ROLES: q['target'] = 'parent'
                    if role in ('swarm-workers', 'arena-runners'): q['assignment_role'] = 'how-explorer'
                    x = r.resolve(q)
                    self.assertEqual(x['status'], 'ready', (mode, role, parent, x))
                    self.assertIsNone(x['observed_effective'])
                    if mode == 'default': self.assertEqual(x['expected_from_config'], q['parent'])
                    elif role in r.MAIN_ROLES:
                        self.assertEqual(x['expected_from_config'], r.ROUTING_CATALOG['difficulty_levels'][mode]['lead'])
                    else:
                        p = x['expected_from_config']
                        self.assertIn(p['effort'], r.MODE_PROFILES[mode][p['model']])
                        self.assertNotIn(p['model'], r.RETIRED)
                        actual = q.get('assignment_role', role)
                        self.assertEqual(p, self.expected_default(mode, actual))
                        self.assertIn(x['quality_status'], ('research-default-provisional', 'qualified-for-tested-contract'))
                        if x['consequential']: self.assertEqual(p, r.ROUTING_CATALOG['difficulty_levels'][mode]['hardest'])

    def test_all_normal_boundaries_and_qualification(self):
        for mode in r.ROUTING_CATALOG['parent_targets']:
            floor = r.ROUTING_CATALOG['difficulty_levels'][mode]['hardest']
            for model in r.MODEL_RANK:
                for effort in r.EFFORT_RANK:
                    for role in ('feature', 'how-explorer', 'acceptance-auditor'):
                        q = self.request(mode, role); p = dict(model=model, effort=effort)
                        q['candidates'] = [{**p, 'reason': 'tested task fit'}]
                        current = model not in r.RETIRED
                        not_below_hardest = role not in r.ROUTING_CATALOG['consequential_roles'] or (
                            r.MODEL_RANK[model] >= r.MODEL_RANK[floor['model']] and r.EFFORT_RANK[effort] >= r.EFFORT_RANK[floor['effort']])
                        separation = not (mode in r.ROUTING_CATALOG['review_separation_modes'] and role == 'feature' and r.MODEL_RANK[model] < r.MODEL_RANK[r.ROUTING_CATALOG['review_decision_minimum_model']])
                        failed = bool(r.known_failures(role, p, role in r.ROUTING_CATALOG['coding_roles']))
                        allowed = effort in r.MODE_PROFILES[mode].get(model, []) and current and not_below_hardest and separation and not failed
                        self.assertEqual(r.resolve(q)['status'] == 'ready', allowed, (mode, role, model, effort))

    def test_default_exact_and_supported_ultra(self):
        for model in ('gpt-6.3-astra', 'gpt-6.2-sol', 'gpt-6.1-terra'):
            q = self.request('default'); q['parent'] = {'model': model, 'effort': 'ultra'}
            self.assertEqual(r.resolve(q)['expected_from_config'], q['parent'])
            q['candidates'] = [dict(model=model, effort='max', reason='cheaper')]
            self.assertEqual(r.resolve(q)['status'], 'blocked')
        for model in ('gpt-6-luna', 'gpt-6-astra'):  # Luna has no ultra; Astra 6 is retired.
            q = self.request('default'); q['parent'] = {'model': model, 'effort': 'ultra' if model == 'gpt-6-luna' else 'xhigh'}
            self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_scoped_ui_qualifications(self):
        for mode in r.ROUTING_CATALOG['parent_targets']:
            x = r.resolve(self.request(mode, 'ui-designer'))
            self.assertTrue(x['implementation']); self.assertTrue(x['task_fit_required'])
            self.assertEqual(x['role_contract']['assignment'], 'bounded-implementation')
            if x['qualification_id']:
                self.assertIn('form', x['qualification_scope'])
                self.assertEqual(x['evidence_contract'], 'note-editor-ui')
        self.assertFalse(r.qualification('visual-reviewer', {'model': 'gpt-6.1-sol', 'effort': 'xhigh'}, True))

    def test_qualification_requires_matching_executable_contract(self):
        # Paired evidence now labels a route; it is no longer required to use one.
        with self.qualified_fixture('refactoring', executable=True) as record:
            q = self.request(); q.update(role='refactoring', candidates=[dict(model=record['model'], effort=record['effort'], reason='implementation')])
            x = r.resolve(q); self.assertEqual(x['status'], 'ready'); self.assertEqual(x['qualification_id'], 'unit-proof')
            self.assertEqual(x['quality_status'], 'qualified-for-tested-contract')
            for change in ({'evidence_contract': 'note-editor-ui'}, {'evidence_contract': None}):
                x = r.resolve({**q, **change}); self.assertEqual(x['status'], 'ready'); self.assertIsNone(x['qualification_id'])
                self.assertEqual(x['quality_status'], 'alternate-profile-provisional')
            record['coding_validation'][0]['passed'] = False
            self.assertIsNone(r.resolve(q)['qualification_id'])
        q = self.request('balanced', 'ui-designer'); q['evidence_contract'] = 'notes-store'
        self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_parent_bound_choice_and_stricter_fallback(self):
        # A named mode does not gate on the launched lead; Default still must be exact.
        q = self.request('balanced', 'how-explorer'); q['parent'] = {'model': 'gpt-6-luna', 'effort': 'medium'}
        x = r.resolve(q); self.assertEqual(x['status'], 'ready')
        self.assertEqual(x['expected_from_config'], r.ROUTING_CATALOG['difficulty_levels']['balanced']['core'])
        self.assertTrue(x['parent_adaptation']['change_needed']); self.assertFalse(x['parent_adaptation']['runtime_switch_performed'])
        q = self.request('default', 'how-explorer'); q['default_profile'] = {'model': 'gpt-6.2-sol', 'effort': 'high'}
        self.assertEqual(r.resolve(q)['status'], 'parent-choice-required')
        q['parent_fallback'] = {'mode': 'default', 'desired': q['default_profile'], 'actual': q['parent'], 'accepted': True}
        self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_parent_proposal_not_switch(self):
        q = self.request(); q.update(target='parent', role='parent-coordinator', parent={'model': 'gpt-6.2-sol', 'effort': 'low'})
        x = r.resolve(q); self.assertEqual(x['status'], 'ready')
        self.assertTrue(x['parent_adaptation']['change_needed']); self.assertFalse(x['parent_adaptation']['runtime_switch_performed'])

    def test_exception_needs_exact_verified_profile_role_contract_and_need(self):
        with self.qualified_fixture('hillclimb', 'gpt-6-luna', 'max', True, 'economy') as ex:
            q = self.request('economy', 'hillclimb')
            q.update(candidates=[dict(model=ex['model'], effort=ex['effort'], reason='parent insufficiency')], implementation=True)
            self.assertEqual(r.resolve(q)['status'], 'blocked')
            q.update(exception_evidence_id=ex['evidence_id'], difficult_task=True, exception_reason='Concrete unmet measured requirement')
            self.assertTrue(r.resolve(q)['exception_applied'])
            for change in ({'role': 'feature'}, {'exception_evidence_id': 'forged'}, {'difficult_task': False}, {'limits': {'effort': 'medium'}}, {'evidence_contract': 'note-editor-ui'}):
                self.assertEqual(r.resolve({**q, **change})['status'], 'blocked')
            good = copy.deepcopy(ex['validation'])
            for change in ({'passed': False}, {'assignment_id': 'unit-1'}, {'repetition': 1}, {'profile_verified': False}, {'packet_sha256': 'different'}, {'profile': {'model': 'gpt-5.6-luna', 'effort': 'max'}}):
                ex['validation'] = copy.deepcopy(good); ex['validation'][1].update(change)
                self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_retired_roles_are_unknown(self):
        for kind in ('scout', 'judge', 'worker'):
            with self.assertRaisesRegex(ValueError, 'unknown role'):
                r.resolve(self.request(role='goal-' + kind))

    def test_aliases_and_explicit_no_mode(self):
        for a, c in [('supreme', 'peak'), ('optimize', 'balanced'), ('budget', 'lean'), ('sprint', 'economy')]: self.assertEqual(r.normalize_mode(a), c)
        q = self.request(); q['preferences'] = {'schema_version': 2, 'active_mode': 'lean', 'policy': 'adaptive', 'parent_policy': 'mode-adaptive', 'roles': {}}
        self.assertEqual(r.resolve(q)['mode'], 'balanced'); q.update(mode=None, role=None)
        self.assertIsNone(r.resolve(q)['mode'])

    def test_overrides_preserved_but_cannot_escape_policy(self):
        pref = {'schema_version': 1, 'policy': 'adaptive', 'parent_policy': 'suggest-at-phase-boundaries', 'roles': {'how explorer': {'preferred_models': ['inherit-parent']}}}
        v = r.migrate_preferences(pref); self.assertEqual(v['schema_version'], 3); self.assertIn('how-explorer', v['roles']); self.assertEqual(pref['schema_version'], 1)
        for model in ('gpt-5.6-terra', 'gpt-5.6-luna', 'gpt-6-sol'):
            q = self.request(); q['preferences'] = {'schema_version': 2, 'policy': 'adaptive', 'parent_policy': 'mode-adaptive', 'active_mode': 'balanced', 'roles': {'feature': {'preferred_models': [model], 'effort_hint': 'medium'}}}
            x = r.resolve(q); self.assertEqual(x['status'], 'blocked'); self.assertTrue(x['rejected'])
            self.assertEqual(x['rejected'][0]['candidate']['model'], model)
            self.assertIn(r.NOT_CURRENT, x['rejected'][0]['reasons'])

    def test_atomic_default_migration_and_preservation(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/'forge.json'; p.write_text(json.dumps({'schema_version': 2, 'policy': 'adaptive', 'parent_policy': 'mode-adaptive', 'active_mode': 'sprint', 'roles': {}})); before = p.read_bytes()
            x = r.set_mode(p, 'economy'); self.assertEqual(Path(x['backup']).read_bytes(), before); self.assertEqual(json.loads(p.read_text())['schema_version'], 3)
            with self.assertRaises(ValueError): r.set_mode(p, 'default')
            r.set_mode(p, 'default', {'model': 'gpt-6.2-sol', 'effort': 'Extra High'})
            self.assertEqual(json.loads(p.read_text())['default_profile']['effort'], 'xhigh'); self.assertEqual(r.set_mode(p, 'default')['status'], 'unchanged')
            p.write_text('{bad'); before = p.read_bytes()
            with self.assertRaises(ValueError): r.set_mode(p, 'peak')
            self.assertEqual(p.read_bytes(), before); link = Path(tmp)/'link'; link.symlink_to(p)
            with self.assertRaises(ValueError): r.set_mode(link, 'peak')

    def test_unavailable_worker_can_fall_back_only_to_permitted_inheritance(self):
        # Peak: the lower qualified fixture (Sol) differs from the parent (Astra), so removing it keeps the parent.
        q = self.request('peak')
        with self.qualified_fixture('feature', executable=True) as profile:
            q['candidates'] = [dict(model=profile['model'], effort=profile['effort'], reason='bounded feature')]
            self.assertEqual(r.resolve(q)['status'], 'ready')
            q['catalog'] = [row for row in q['catalog'] if row['model'] != profile['model']]
            self.assertEqual(r.resolve(q)['status'], 'blocked')

        q['candidates'] = [{'model': 'inherit-parent', 'reason': 'requested worker model unavailable'}]
        self.assertEqual(r.resolve(q)['status'], 'blocked')  # a named preset role never copies the lead
        q.pop('role'); q['mode'] = None  # role-less work may still inherit a current lead
        fallback = r.resolve(q)
        self.assertEqual(fallback['status'], 'ready')
        self.assertEqual(fallback['requested'], {})
        self.assertEqual(fallback['expected_from_config'], q['parent'])
        self.assertIsNone(fallback['observed_effective'])
        self.assertEqual(r.resolve({**q, 'limits': {'effort': 'low'}})['status'], 'blocked')
        self.assertNotEqual(r.resolve({**q, 'catalog': []})['status'], 'ready')  # unverified lead cannot dispatch

    def test_explicit_limits_and_role_pins(self):
        q = self.request('balanced', 'architect-runners'); q.update(candidates=[{**q['parent'], 'reason': 'judgment'}], limits={'effort': 'medium'})
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        q = self.request(); q['role_config'] = {'model': 'gpt-6.3-astra', 'effort': 'xhigh'}; self.assertEqual(r.resolve(q)['status'], 'blocked')
        q = self.request(); q.pop('role')
        with self.assertRaises(ValueError): r.resolve(q)
        for value in ({}, [], False, 0, '', None, {'model': [], 'effort': 'high'}):
            with self.assertRaises(ValueError): r.resolve({**self.request('default'), 'default_profile': value})

    def test_lower_implementation_and_consequential_flag(self):
        with self.qualified_fixture('refactoring', executable=True) as proof:
            q = self.request('peak', 'refactoring'); q['candidates'] = [{**{k: proof[k] for k in ('model', 'effort')}, 'reason': 'tested routine implementation'}]
            self.assertEqual(r.resolve(q)['status'], 'ready')
            q['consequential'] = True; self.assertEqual(r.resolve(q)['status'], 'blocked')
            q.pop('candidates'); self.assertEqual(r.resolve(q)['expected_from_config']['model'], q['parent']['model'])
        for flag in ('consequential', 'implementation'):
            with self.assertRaises(ValueError): r.resolve({**self.request(), flag: 'false'})

    def test_qualified_consequential_default_can_reduce_reasoning_only(self):
        # Consequential judgment never drops below the mode's Hardest row.
        six = {'architect-runners', 'interrogate-reviewers', 'reflect-judgment',
               'arena-cross-judge-pool', 'acceptance-auditor', 'how-critics'}
        self.assertTrue(six <= set(r.ROUTING_CATALOG['consequential_roles']))
        for mode in r.ROUTING_CATALOG['parent_targets']:
            hardest = r.ROUTING_CATALOG['difficulty_levels'][mode]['hardest']
            for role in sorted(six):
                q = self.request(mode, role); q['candidates'] = [dict(model='gpt-6-luna', effort='low', reason='cheap')]
                out = r.resolve(q)
                self.assertEqual(out['status'], 'blocked', (mode, role))
                self.assertIn('consequential judgment uses at least the Hardest row', out['rejected'][0]['reasons'], (mode, role))
                q = self.request(mode, role); q.pop('task_reason', None)
                with self.assertRaises(ValueError): r.resolve(q)
                q = self.request(mode, role); q['candidates'] = [dict(model='inherit-parent', reason='requested model unavailable')]
                self.assertEqual(r.resolve(q)['status'], 'blocked', (mode, role))
            for bad in (None, 37, '   '):
                q = self.request(mode, 'feature'); q['candidates'] = [dict(model=hardest['model'], effort=hardest['effort'], reason=bad)]
                self.assertEqual(r.resolve(q)['status'], 'blocked')
        for mode in ('default', None):  # a profile equal to the parent still needs a valid supplied reason
            for bad in (37, '   '):
                q = self.request(mode)
                if mode is None: q.pop('role')
                q['candidates'] = [dict(q['parent'], reason=bad)]
                self.assertEqual(r.resolve(q)['status'], 'blocked', (mode, bad))
        for mode in r.ROUTING_CATALOG['parent_targets']:
            hardest = r.ROUTING_CATALOG['difficulty_levels'][mode]['hardest']
            for role in r.ROUTING_CATALOG['consequential_roles']:
                self.assertEqual(r.resolve(self.request(mode, role))['expected_from_config'], hardest)
            q = self.request(mode, 'scope-reviewer'); q['consequential'] = True
            self.assertEqual(r.resolve(q)['expected_from_config'], hardest)
            q = self.request(mode, 'acceptance-auditor'); q['candidates'] = [dict(model=hardest['model'], effort='low', reason='cheap')]
            self.assertEqual(r.resolve(q)['status'], 'blocked')
            q['preferences'] = {'schema_version': 3, 'policy': 'adaptive', 'parent_policy': 'mode-adaptive', 'active_mode': mode, 'default_profile': None,
                                'roles': {'acceptance-auditor': {'preferred_models': ['gpt-6-luna'], 'effort_hint': 'low'}}}
            q.pop('candidates'); self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_hard_inheritance_and_cross_family_consultant(self):
        for mode in r.ROUTING_CATALOG['parent_targets']:
            for role in ('hillclimb', 'hardest-tasks'):
                q = self.request(mode, role); q['parent'] = {'model': 'gpt-6.1-terra', 'effort': 'low'}
                x = r.resolve(q); self.assertEqual(x['status'], 'ready')
                self.assertEqual(x['expected_from_config'], r.ROUTING_CATALOG['difficulty_levels'][mode]['hardest']); self.assertFalse(x['exception_applied'])
        # Lean's Hardest row sits above its lead: the lead no longer caps helpers.
        q = self.request('lean', 'hardest-tasks'); x = r.resolve(q)
        self.assertEqual(q['parent'], {'model': 'gpt-6.3-astra', 'effort': 'medium'})
        self.assertEqual(x['expected_from_config'], {'model': 'gpt-6.3-astra', 'effort': 'high'})
        for mode in ('lean', 'economy'):
            with self.qualified_fixture('hardest-tasks', 'gpt-6.3-astra', 'max', True, mode) as ex:
                q = self.request(mode, 'hardest-tasks'); q.update(candidates=[dict(model=ex['model'], effort=ex['effort'], reason='bounded consultant')], difficult_task=True, exception_reason='Concurrent retry requirement not met', exception_evidence_id=ex['evidence_id'])
                self.assertTrue(r.resolve(q)['exception_applied'])
                q['limits'] = {'model': 'gpt-6.2-sol'}; self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_unqualified_max_ultra_cannot_escalate(self):
        for model in ('gpt-6.3-astra', 'gpt-6-astra'):
            for level in ('max', 'ultra'):
                q = self.request('peak', 'hardest-tasks'); q.update(candidates=[dict(model=model, effort=level, reason='hard')], difficult_task=True, exception_evidence_id='made-up', exception_reason='harder')
                self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_desired_parent_is_not_an_unqualified_fallback_escape(self):
        # Explicit candidates stay inside the mode pool; the launched lead is no escape.
        q = self.request(); q['parent'] = {'model': 'gpt-6.3-astra', 'effort': 'xhigh'}
        q['candidates'] = [{**q['parent'], 'reason': 'copy the lead'}]
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        q = self.request(); q['candidates'] = [{**q['parent'], 'reason': 'disclosed parent fallback'}]
        x = r.resolve(q); self.assertEqual(x['status'], 'ready'); self.assertEqual(x['quality_status'], 'parent-profile-provisional')

    def test_pin_does_not_qualify_an_alternate_profile(self):
        q = self.request('balanced', 'how-explorer')
        q.update(role_config={'effort': 'low'},
                 candidates=[dict(model=q['parent']['model'], effort='medium', reason='observed pin')])
        x = r.resolve(q); self.assertEqual(x['status'], 'blocked')
        self.assertIn('role pins change the qualified candidate', x['rejected'][0]['reasons'])

    def test_review_support_and_decision_separation(self):
        for mode in r.ROUTING_CATALOG['parent_targets']:
            for role in r.ROUTING_CATALOG['review_support_roles']:
                q = self.request(mode, role); x = r.resolve(q)
                self.assertEqual(x['status'], 'ready'); self.assertIn(x['expected_from_config']['model'], r.ROUTING_CATALOG['review_support_models'])
                for flag in ('implementation', 'consequential'): self.assertEqual(r.resolve({**q, flag: True})['status'], 'blocked')
                q['candidates'] = [{**q['parent'], 'reason': 'monitor'}]
                self.assertEqual(r.resolve(q)['status'], 'blocked')  # every lead, Economy's Sol included
                q['candidates'] = [{'model': 'gpt-6.1-terra', 'effort': 'low', 'reason': 'support'}]
                self.assertEqual(r.resolve(q)['status'], 'ready')
        for mode in r.ROUTING_CATALOG['review_separation_modes']:
            for role in r.ROUTING_CATALOG['review_decision_roles']:
                q = self.request(mode, role); x = r.resolve(q); self.assertEqual(x['status'], 'ready')
                self.assertGreaterEqual(r.MODEL_RANK[x['expected_from_config']['model']], r.MODEL_RANK[r.ROUTING_CATALOG['review_decision_minimum_model']])
                q['candidates'] = [dict(model='gpt-6-luna', effort='low', reason='cheap')]
                self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_review_phase_respects_default_caps_and_missing_profiles(self):
        for role in ('status-monitor', 'findings-consolidator', 'scope-reviewer'):
            q = self.request('default', role); self.assertEqual(r.resolve(q)['expected_from_config'], q['parent'])
        q = self.request('balanced', 'status-monitor'); q['catalog'] = [x for x in q['catalog'] if x['model'] != 'gpt-6-luna']
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        q = self.request('balanced', 'scope-reviewer'); q['limits'] = {'model': 'gpt-6-luna'}; self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_arrangements_preserve_actual_function_without_blanket_profile(self):
        for mode, mapping in r.role_map().items():
            self.assertEqual(len(mapping), 43)
            for wrapper in ('swarm-workers', 'arena-runners'):
                self.assertEqual(mapping[wrapper], {'assignment_role_required': True})
                q = self.request(mode, wrapper); self.assertEqual(r.resolve(q)['status'], 'assignment-required')
                for role in ('how-explorer', 'refactoring', 'correctness-reviewer'):
                    q['assignment_role'] = role
                    actual = r.resolve(q); direct = r.resolve(self.request(mode, role))
                    self.assertEqual(actual['status'], direct['status']); self.assertEqual(actual.get('expected_from_config'), direct.get('expected_from_config')); self.assertEqual(actual['role'], role)
                q['assignment_role'] = wrapper; self.assertEqual(r.resolve(q)['status'], 'assignment-required')

    def test_no_mode_uses_the_balanced_table(self):
        # Owner decision (2 Jan 2027): no mode means the Balanced rows, whatever the lead.
        balanced = r.ROUTING_CATALOG['difficulty_levels']['balanced']
        for lead in ({'model': 'gpt-6.3-astra', 'effort': 'xhigh'}, {'model': 'gpt-6.1-terra', 'effort': 'low'}):
            for role in r.ROLES - r.MAIN_ROLES - {'swarm-workers', 'arena-runners'}:
                q = self.request(None, role); q['parent'] = lead
                x = r.resolve(q)
                self.assertEqual(x['status'], 'ready', (lead, role, x.get('rejected')))
                self.assertEqual(x['mode'], 'balanced'); self.assertEqual(x['mode_source'], 'no-mode-uses-balanced')
                self.assertEqual(x['expected_from_config'], r.ROLE_PROFILES['balanced'][role], role)
        # No lead copying and no paired-evidence rule: a cheaper feature helper is fine.
        q = self.request(None, 'feature'); q['parent'] = {'model': 'gpt-6.3-astra', 'effort': 'xhigh'}
        q['candidates'] = [{'model': 'gpt-6.2-sol', 'effort': 'high', 'reason': 'bounded implementation'}]
        self.assertEqual(r.resolve(q)['status'], 'ready')
        # The Hardest floor still protects judging roles.
        q = self.request(None, 'acceptance-auditor'); q['parent'] = {'model': 'gpt-6.3-astra', 'effort': 'xhigh'}
        q['candidates'] = [{'model': 'gpt-6-luna', 'effort': 'medium', 'reason': 'cheap'}]
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        self.assertEqual(r.resolve(self.request(None, 'acceptance-auditor'))['expected_from_config'], balanced['hardest'])
        # Only current models, and no role means plain inheritance of a current lead.
        q = self.request(None, None); q.pop('role'); q['parent'] = {'model': 'gpt-6-astra', 'effort': 'high'}
        self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_unresolved_arrangement_cli_fails(self):
        for role in ('swarm-workers', 'arena-runners'):
            result = subprocess.run([sys.executable, r.__file__],
                                    input=json.dumps(self.request(role=role)),
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout)['status'], 'assignment-required')

    def test_architectural_critics_cannot_opt_out(self):
        q = self.request('balanced', 'how-critics'); q['consequential'] = False
        x = r.resolve(q); self.assertTrue(x['consequential']); self.assertEqual(x['expected_from_config']['model'], q['parent']['model'])
        q['candidates'] = [dict(model='gpt-6-luna', effort='low', reason='cheap')]; self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_fixture_scope_is_not_general_quality(self):
        x = r.resolve(self.request('balanced', 'ui-designer'))
        self.assertTrue(x['task_fit_required']); self.assertIn('not general role competence', x['qualification_scope'])
        self.assertNotEqual(x['expected_from_config']['model'], 'gpt-6-luna')

    def test_failure_record_moves_the_job_up_one_row(self):
        levels = r.ROUTING_CATALOG['difficulty_levels']['balanced']
        failure = lambda p: {'profile': dict(p), 'evidence_id': 'unit-failure'}
        original = copy.deepcopy(r.ROUTING_CATALOG['known_failures'])
        try:
            r.ROUTING_CATALOG['known_failures']['how-explorer'] = [failure(levels['core'])]
            x = r.resolve(self.request('balanced', 'how-explorer'))
            self.assertEqual(x['expected_from_config'], levels['hardest'])
            self.assertEqual(x['stepped_up_from'], [levels['core']])
            r.ROUTING_CATALOG['known_failures']['how-explorer'].append({**failure(levels['hardest']), 'coding_only': True})
            self.assertEqual(r.resolve(self.request('balanced', 'how-explorer'))['expected_from_config'], levels['hardest'])
            # A measured Luna chore that fails moves to the Chores row, then Routine.
            r.ROUTING_CATALOG['known_failures']['reflect-tooling'] = [failure({'model': 'gpt-6-luna', 'effort': 'low'})]
            self.assertEqual(r.resolve(self.request('balanced', 'reflect-tooling'))['expected_from_config'], levels['chores'])
            r.ROUTING_CATALOG['known_failures']['reflect-tooling'].append(failure(levels['chores']))
            self.assertEqual(r.resolve(self.request('balanced', 'reflect-tooling'))['expected_from_config'], levels['routine'])
            # Explicit candidates and saved preferences cannot pick a failed profile.
            q = self.request('balanced', 'how-explorer'); q['candidates'] = [{**levels['core'], 'reason': 'cheaper'}]
            self.assertIn('recorded failure for this job and profile; use the next harder row', r.resolve(q)['rejected'][0]['reasons'])
            q.pop('candidates'); q['preferences'] = {'schema_version': 3, 'policy': 'adaptive', 'parent_policy': 'mode-adaptive', 'active_mode': 'balanced',
                                                    'default_profile': None, 'roles': {'how-explorer': {'preferred_models': [levels['core']['model']], 'effort_hint': levels['core']['effort']}}}
            self.assertEqual(r.resolve(q)['status'], 'blocked')
            # Every row failed: blocked, not a failed profile reported as ready.
            r.ROUTING_CATALOG['known_failures']['how-explorer'] = [failure(levels['core']), failure(levels['hardest'])]
            x = r.resolve(self.request('balanced', 'how-explorer'))
            self.assertEqual(x['status'], 'blocked')
            self.assertIn('every harder row also has a recorded failure', ' '.join(x['rejected'][0]['reasons']))
            self.assertTrue(x['rejected'][0]['known_failures'])
        finally:
            r.ROUTING_CATALOG['known_failures'] = original
        self.assertEqual(r.resolve(self.request('balanced', 'how-explorer'))['stepped_up_from'], [])

    def test_current_models_only_and_lead_is_metadata(self):
        q = self.request('default'); q['parent'] = {'model': 'gpt-5.6-sol', 'effort': 'high'}
        q['candidates'] = [{'model': 'inherit-parent', 'reason': 'inherit'}]
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        q = self.request(None, None); q.pop('role'); q['parent'] = {'model': 'gpt-5.6-sol', 'effort': 'high'}
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        q = self.request('default', 'parent-coordinator'); q.update(target='parent', parent={'model': 'gpt-6-astra', 'effort': 'high'})
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        # A named-mode helper does not need the launched lead in its dispatch catalogue.
        q = self.request('economy', 'feature'); q['parent'] = {'model': 'gpt-6.3-astra', 'effort': 'xhigh'}
        q['catalog'] = [{'model': m, 'efforts': e} for m, e in r.MODE_PROFILES['economy'].items()]
        x = r.resolve(q); self.assertEqual(x['status'], 'ready'); self.assertEqual(x['expected_from_config'], {'model': 'gpt-6.2-sol', 'effort': 'medium'})
        q['catalog'] = [row for row in q['catalog'] if row['model'] != 'gpt-6.2-sol']
        self.assertEqual(r.resolve(q)['status'], 'blocked')

    def test_round_three_edges(self):
        # Callers cannot supply escalation history.
        q = self.request('balanced', 'how-explorer')
        q['candidates'] = [{'model': 'gpt-6-luna', 'effort': 'low', 'reason': 'x', 'stepped_up_from': [{'model': 'gpt-6-luna', 'effort': 'low'}]}]
        x = r.resolve(q); self.assertEqual(x['status'], 'blocked')
        self.assertNotIn('every harder row', ' '.join(x['rejected'][0]['reasons']))
        q['candidates'][0]['stepped_up_from'] = None
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        # A preset helper does not need the lead's effort; inheritance does.
        q = self.request('balanced', 'how-explorer'); q['parent'] = {'model': 'gpt-6.3-astra'}
        self.assertEqual(r.resolve(q)['status'], 'ready')
        q['candidates'] = [{'model': 'inherit-parent', 'reason': 'inherit'}]
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        # The same UI fixture failure applies to every role bound to that contract.
        for role in ('ui-designer', 'ux-flow-designer', 'interaction-designer'):
            q = self.request('economy', role); q['evidence_contract'] = 'note-editor-ui'
            q['candidates'] = [{'model': 'gpt-6-luna', 'effort': 'medium', 'reason': 'cheaper'}]
            self.assertEqual(r.resolve(q)['status'], 'blocked', role)
        # UI roles share the fixture's failures for escalation and handoff, not only rejection.
        levels = r.ROUTING_CATALOG['difficulty_levels']['balanced']
        original = r.ROUTING_CATALOG['known_failures']
        r.ROUTING_CATALOG['known_failures'] = {**original, 'ui-designer': [{'profile': levels['core'], 'evidence_id': 'synthetic'}]}
        try:
            for role in ('ui-designer', 'ux-flow-designer', 'interaction-designer'):
                q = self.request('balanced', role); q['evidence_contract'] = 'note-editor-ui'
                x = r.resolve(q)
                self.assertEqual(x['status'], 'ready', role)
                self.assertEqual(x['stepped_up_from'], [levels['core']], role)
                self.assertTrue(x['known_quality_failures'], role)
        finally:
            r.ROUTING_CATALOG['known_failures'] = original
        # The UI fixture's failures stay with the UI roles; fixture qualifications need a match.
        q = self.request('economy', 'reflect-divergent'); q['evidence_contract'] = 'note-editor-ui'
        q['candidates'] = [{'model': 'gpt-6-luna', 'effort': 'medium', 'reason': 'cheap'}]
        x = r.resolve(q); self.assertEqual(x['status'], 'ready')
        ids = [f.get('evidence_id') or str(f.get('findings')) for f in x['known_quality_failures']]
        self.assertEqual(len(ids), len(set(ids)))
        q = self.request('economy', 'interaction-designer'); q['evidence_contract'] = 'notes-store'
        q['candidates'] = [{'model': 'gpt-6-luna', 'effort': 'medium', 'reason': 'cheap'}]
        self.assertNotEqual(r.resolve(q).get('quality_status'), 'qualified-for-tested-contract')
        # An unsupported Default is refused before any parent question.
        q = self.request('default'); q['parent'] = {'model': 'gpt-6-luna', 'effort': 'high'}
        q['default_profile'] = {'model': 'gpt-6-luna', 'effort': 'ultra'}
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        # An unavailable Default is refused before any parent question.
        q = self.request('default'); q['parent'] = {'model': 'gpt-6-luna', 'effort': 'high'}
        q['default_profile'] = {'model': 'gpt-6.2-sol', 'effort': 'high'}
        q['catalog'] = [{'model': 'gpt-6-luna', 'efforts': ['high']}]
        self.assertEqual(r.resolve(q)['status'], 'blocked')
        # Explicit preset candidates need a task-fit reason whatever the lead is.
        for lead in ({'model': 'gpt-6.2-sol', 'effort': 'high'}, {'model': 'gpt-6-luna', 'effort': 'high'}):
            q = self.request('balanced', 'how-explorer'); q['parent'] = lead
            q['candidates'] = [{'model': 'gpt-6.2-sol', 'effort': 'high'}]
            self.assertEqual(r.resolve(q)['status'], 'blocked', lead)
        # Callers cannot claim table provenance for an explicit override.
        q = self.request('balanced', 'how-explorer')
        q['candidates'] = [{'model': 'gpt-6.2-sol', 'effort': 'high', 'reason': 'x', 'source': 'mode-role-default'}]
        self.assertNotEqual(r.resolve(q)['quality_status'], 'research-default-provisional')
        # Setup refuses a Default outside the four current models.
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                r.set_mode(Path(d) / 'p.json', 'default', {'model': 'gpt-5.5', 'effort': 'high'})
            with self.assertRaises(ValueError):
                r.set_mode(Path(d) / 'p.json', 'default', {'model': 'gpt-6-luna', 'effort': 'ultra'})
            saved = Path(d) / 'old.json'
            saved.write_text(json.dumps({'schema_version': 3, 'policy': 'adaptive', 'parent_policy': 'mode-adaptive', 'active_mode': 'balanced',
                                         'default_profile': {'model': 'gpt-5.6-sol', 'effort': 'high'}, 'roles': {}}))
            with self.assertRaises(ValueError):
                r.set_mode(saved, 'default')  # a saved retired Default cannot be reactivated
            self.assertEqual(r.set_mode(saved, 'lean')['active_mode'], 'lean')  # old files stay usable for presets
            self.assertFalse((Path(d) / 'p.json').exists())

    def test_consultant_exception_keeps_consequential_floor(self):
        with self.qualified_fixture('hillclimb', 'gpt-6-luna', 'max', True, 'balanced') as ex:
            q = self.request('balanced', 'hillclimb')
            q.update(candidates=[dict(model=ex['model'], effort=ex['effort'], reason='consultant')],
                     exception_evidence_id=ex['evidence_id'], difficult_task=True, exception_reason='Concrete unmet requirement')
            self.assertTrue(r.resolve(q)['exception_applied'])
            self.assertEqual(r.resolve({**q, 'consequential': True})['status'], 'blocked')
            original = r.ROUTING_CATALOG.get('known_failures', {})
            r.ROUTING_CATALOG['known_failures'] = {**original, 'hillclimb': [{'profile': {'model': ex['model'], 'effort': ex['effort']}, 'evidence_id': 'synthetic'}]}
            try:
                x = r.resolve(q)  # a recorded failure blocks even a qualified consultant
                self.assertEqual(x['status'], 'blocked'); self.assertTrue(x['rejected'][0]['known_failures'])
            finally:
                r.ROUTING_CATALOG['known_failures'] = original
