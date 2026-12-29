import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import skill_use_eval as kit

if not kit.ORDERS.exists():  # maintainer eval data is not in release packages
    raise unittest.SkipTest('skill-use eval data not packaged')


TARGET = 'integrated-workflow'
OTHER = 'project-readiness'
TEXT = 'first line\nlast line\n'
INFO = {'sha256': hashlib.sha256(TEXT.rstrip().encode()).hexdigest(), 'size': '2 lines, 21 bytes'}


def metadata(harness):
    return dict(harness=harness, status='done', work='/pantry', files={TARGET: INFO, OTHER: INFO},
                order=dict(id='1', skill=TARGET, should_open=True))


def fixture(harness, case):
    name = OTHER if case == 'wrong' else TARGET
    path = f'/pantry/{kit.FOLDERS[harness]}/{name}/SKILL.md'
    call = case in ('call', 'wrong', 'failed')
    partial = case == 'partial'
    failed = case == 'failed'
    mention = case == 'mention'
    if harness == 'claude':
        block = dict(type='tool_use', id='x', name='Skill' if call else 'Read',
                     input={'skill': name} if call else {'file_path': path})
        result = dict(type='tool_result', tool_use_id='x', is_error=failed,
                      content='ok' if call else '1→first line\n' if partial else '1→first line\n2→last line')
        if mention:
            block = dict(type='text', text=f'I used {name} and read {path}')
        return [dict(type='assistant', message={'content': [block]}),
                dict(type='user', message={'content': [result]}),
                dict(type='result', subtype='success', is_error=False)]
    if harness == 'codex':
        item = dict(type='command_execution', status='completed', exit_code=0,
                    command=f"/bin/zsh -lc 'cat {path}'", aggregated_output='first line' if partial else TEXT)
        if call:
            item = dict(type='dynamic_tool_call', status='completed', tool='skill',
                        arguments={'name': name}, success=not failed)
        if mention:
            item = dict(type='agent_message', text=f'I ran cat {path}\n{TEXT}')
        return [dict(type='item.completed', item=item), dict(type='turn.completed')]
    tool = (dict(name='use_skill', parameters={'name': name}) if call else
            dict(name='read_file', parameters={'Path': path}, output='1 lines, 11 bytes' if partial else INFO['size']))
    if failed:
        tool['error'] = {'message': 'denied'}
    step = dict(state='DONE', step_type='tool', tool_info=tool)
    if mention:
        step = dict(state='DONE', step_type='agent_response', text_delta=f'I used {name} at {path}')
    return [dict(event='step_update', step_update=step), dict(event='result', result={'status': 'SUCCESS'})]


class SkillUseTests(unittest.TestCase):
    def test_commands(self):
        with tempfile.TemporaryDirectory() as d, patch.object(Path, 'home', return_value=Path(d)):
            paths = [Path(d) / p / 'SKILL.md' for p in
                     ('.agents/skills/one', '.codex/skills/two', '.codex/skills/group/three')]
            for path in paths:
                path.parent.mkdir(parents=True)
                path.touch()
            linked = Path(d) / 'linked'
            linked.mkdir()
            (linked / 'SKILL.md').touch()
            (Path(d) / '.agents/skills/link').symlink_to(linked, target_is_directory=True)
            paths.append(linked / 'SKILL.md')
            for harness in ('claude', 'codex', 'agy'):
                args = argparse.Namespace(harness=harness, model='local-id', effort='medium')
                cmd = kit.command(args, 'my order')
                self.assertEqual(cmd[0], harness)
                self.assertEqual(cmd[cmd.index('--model') + 1], args.model)
                self.assertEqual(cmd[cmd.index('--effort') + 1], args.effort)
                self.assertEqual(cmd[-1], 'my order')
                if harness == 'codex':
                    self.assertEqual(cmd[1], 'exec')
                    self.assertIn('--json', cmd)
                    rules = cmd[cmd.index('-c') + 1]
                    for path in paths:
                        self.assertIn('{path=' + json.dumps(str(path.resolve())) + ',enabled=false}', rules)
                else:
                    self.assertEqual(cmd[-2], '-p')
                    self.assertEqual(cmd[cmd.index('--output-format') + 1], 'stream-json')

    def test_orders(self):
        orders = json.loads(kit.ORDERS.read_text())
        skills = {p.parent.name for p in (kit.ROOT / kit.SKILLS).glob('*/SKILL.md')}
        ids = {o['id'] for o in orders}
        self.assertEqual(len(ids), len(orders))
        self.assertTrue({str(i) for i in range(1, 15)} <= ids)
        # The evaluator can run in a 1.4 checkout before the two new skills land.
        if skills.isdisjoint(kit.POST_V14):
            skills.update(kit.POST_V14)
        for order in orders:
            self.assertEqual(set(order), {'id', 'skill', 'should_open', 'prompt'})
            self.assertTrue(order['id'].strip())
            self.assertIsInstance(order['should_open'], bool)
            self.assertIn(order['skill'], skills)
            prompt = order['prompt'].lower().replace('-', ' ')
            self.assertTrue(prompt.strip())
            for name in skills:
                self.assertNotRegex(prompt, r'\b' + re.escape(name.replace('-', ' ')) + r'\b')

    def test_claude_child_environment(self):
        allowed = {name: 'fixture' for name in ('HOME', 'PATH', 'USER', 'LANG', 'TERM', 'TMPDIR')}
        parent = dict(allowed, CLAUDE_TEST='x', ANTHROPIC_TEST='y', OTHER='z')
        with tempfile.TemporaryDirectory() as d, patch('os.environ', parent), \
                patch.object(subprocess, 'run') as run, patch('sys.stdout', io.StringIO()):
            args = argparse.Namespace(out=Path(d), order='7', model='local', effort='low',
                                      harness='claude', variant='none')
            run.return_value.returncode = 0
            kit.run(args)
            self.assertEqual(run.call_args.args[0][0], 'claude')
            self.assertEqual(run.call_args.kwargs.get('env'), allowed)

    def test_missing_current_target_stops_before_launch(self):
        args = argparse.Namespace(order='7', harness='claude', variant='current')
        with patch.object(kit, 'install', return_value={}), patch.object(subprocess, 'run') as run:
            with self.assertRaisesRegex(ValueError, 'Missing current skill: forge-ketchup'):
                kit.run(args)
            self.assertEqual(run.call_args_list[0].args[0][0], 'git')
            self.assertEqual(run.call_count, 1)

    def test_absent_skill_cannot_earn_credit(self):
        for variant in ('v14', 'none'):
            meta = dict(metadata('claude'), variant=variant, files={})
            meta['order']['skill'] = 'forge-ketchup'
            events = fixture('claude', 'call')
            events[0]['message']['content'][0]['input']['skill'] = 'forge-ketchup'
            self.assertEqual(kit.judge(meta, events), 'wrong (forge-ketchup)')
            self.assertEqual(kit.judge(meta, fixture('claude', 'mention')), 'not opened')

    def test_tool_log_verdicts(self):
        for harness in kit.FOLDERS:
            meta = metadata(harness)
            for case, expected in [('call', 'opened'), ('full', 'opened'), ('mention', 'not opened'),
                                   ('partial', 'not opened'), ('failed', 'not opened'),
                                   ('wrong', f'wrong ({OTHER})')]:
                with self.subTest(harness=harness, case=case):
                    self.assertEqual(kit.judge(meta, fixture(harness, case)), expected)
            wrong = fixture(harness, 'full')
            meta['order']['skill'] = OTHER
            self.assertEqual(kit.judge(meta, wrong), f'wrong ({TARGET})')
            meta['order']['skill'] = TARGET
            self.assertTrue(kit.judge(meta, fixture(harness, 'full')[:-1]).startswith('not run'))
            meta['order']['should_open'] = False
            self.assertEqual(kit.judge(meta, fixture(harness, 'full')), f'wrong ({TARGET})')
            self.assertEqual(kit.judge(meta, fixture(harness, 'mention')), 'not opened')

    def test_target_and_prerequisite_both_opened(self):
        meta = metadata('agy')
        events = fixture('agy', 'full')
        other = json.loads(json.dumps(events[0]).replace(TARGET, OTHER))
        self.assertEqual(kit.judge(meta, [other] + events), f'opened [also {OTHER}]')

    def test_external_skill_warns_without_credit(self):
        meta = metadata('agy')
        meta.update(variant='none', files={})
        events = fixture('agy', 'full')
        tool = events[0]['step_update']['tool_info']
        tool['parameters']['Path'] = f'/personal/plugins/skills/{TARGET}/SKILL.md'
        warning = f' [external skill: {TARGET}]'
        self.assertEqual(kit.judge(meta, events), 'not opened' + warning)
        tool['error'] = 'denied'
        self.assertEqual(kit.judge(meta, events), 'not opened')
        meta = dict(metadata('codex'), variant='v14')
        events = fixture('codex', 'full')
        events[0]['item']['command'] = f'cat ../personal/{TARGET}/SKILL.md'
        self.assertEqual(kit.judge(meta, events), 'not opened' + warning)
        self.assertEqual(kit.judge(meta, events[:1] + fixture('codex', 'full')), 'opened' + warning)

    def test_codex_error_and_invalid_arguments(self):
        meta = metadata('codex')
        for fields in ({'error': 'skill not found'}, {'arguments': None}, {'arguments': json.dumps({'name': TARGET})}):
            with self.subTest(fields=fields):
                events = fixture('codex', 'call')
                item = events[0]['item']
                del item['success']
                item.update(fields)
                self.assertEqual(kit.judge(meta, events), 'not opened')

    def test_claude_file_content_is_not_shared_across_reads(self):
        meta = metadata('claude')
        calls, results, done = fixture('claude', 'full')
        results['tool_use_result'] = {'file': {'content': TEXT}}
        results['message']['content'][0]['content'] = 'summary'
        self.assertEqual(kit.judge(meta, [calls, results, done]), 'opened')
        partial, excerpt, _ = fixture('claude', 'partial')
        read = calls['message']['content'][0]
        read.update(id='y', input={'file_path': f'/pantry/.claude/skills/{OTHER}/SKILL.md'})
        results['message']['content'][0].update(tool_use_id='y', content=TEXT)
        partial['message']['content'][0]['input']['limit'] = 1
        calls['message']['content'].extend(partial['message']['content'])
        results['message']['content'].extend(excerpt['message']['content'])
        self.assertEqual(kit.judge(meta, [calls, results, done]), f'wrong ({OTHER})')

    def test_shell_reads(self):
        path = f'.agents/skills/{TARGET}/SKILL.md'
        for output, verdict in [(TEXT.replace('\n', '\r\n'), 'opened'), ('first line', 'not opened')]:
            events = fixture('codex', 'full')
            events[0]['item'].update(command=f"sed -n '1,2p' {path}", aggregated_output=output)
            self.assertEqual(kit.judge(metadata('codex'), events), verdict)
            events = fixture('agy', 'full')
            tool = events[0]['step_update']['tool_info']
            tool.update(name='run_command', parameters={'CommandLine': f'cat {path}'},
                        output='Command exited with code 0.\n\nCommand output:\n' + output)
            self.assertEqual(kit.judge(metadata('agy'), events), verdict)
            tool['output'] = tool['output'].replace('code 0', 'code 1')
            self.assertEqual(kit.judge(metadata('agy'), events), 'not opened')

    def test_work_path_alias(self):
        with tempfile.TemporaryDirectory() as d:
            alias = Path(d) / 'alias'
            (Path(d) / 'work').mkdir()
            alias.symlink_to(Path(d) / 'work', target_is_directory=True)
            meta = dict(metadata('codex'), work=str((Path(d) / 'work').resolve()))
            events = fixture('codex', 'full')
            events[0]['item']['command'] = f'cat "{alias}/sub/../.agents/skills/{TARGET}/SKILL.md"'
            self.assertEqual(kit.judge(meta, events), 'opened')

    def test_reject_misleading_reads(self):
        for harness in kit.FOLDERS:
            meta = dict(harness=harness, status='done', work='/pantry',
                        files={TARGET: INFO}, order=dict(skill=TARGET, should_open=True))
            events = fixture(harness, 'full')
            if harness == 'agy':
                events[0]['step_update']['tool_info']['parameters']['EndLine'] = 1
            elif harness == 'codex':
                events[0]['item']['command'] = f'echo .agents/skills/{TARGET}/SKILL.md'
            else:
                events[1]['message']['content'][0]['tool_use_id'] = 'unrelated'
            self.assertEqual(kit.judge(meta, events), 'not opened')

    def test_run_and_replay_without_a_provider(self):
        def fake(cmd, cwd, **kwargs):
            if cmd[0] == 'git':
                self.assertFalse(list(cwd.iterdir()))
                return
            self.assertEqual(cmd[0], 'codex')
            self.assertIn('empty', cmd[-1])
            self.assertNotIn(TARGET, cmd[-1])
            self.assertGreater(kwargs['timeout'], 0)
            folder = cwd / '.agents/skills'
            if args.variant == 'none':
                self.assertFalse(folder.exists())
                raise subprocess.TimeoutExpired(cmd, 1)
            for name in (TARGET, OTHER):
                path = Path(name) / 'SKILL.md'
                self.assertEqual((folder / path).read_bytes(), (kit.ROOT / kit.SKILLS / path).read_bytes())
            for event in fixture('codex', 'mention'):
                kwargs['stdout'].write((json.dumps(event) + '\n').encode())
            return subprocess.CompletedProcess(cmd, 0)

        with tempfile.TemporaryDirectory() as d, patch.object(subprocess, 'run', fake), \
                patch.object(Path, 'home', return_value=Path(d)), \
                patch('sys.stdout', new_callable=io.StringIO) as output:
            args = argparse.Namespace(out=Path(d), order='1', model='local', effort='low',
                                      harness='codex', variant='current')
            for args.order in ('1', '2'):
                kit.run(args)
            args.order = '1'
            args.variant = 'none'
            with self.assertRaisesRegex(ValueError, 'timeout'):
                kit.run(args)
            kit.replay(args.out)
            self.assertIn('current 1 integrated-workflow not opened', output.getvalue())
            self.assertIn('current 2 integrated-workflow not opened', output.getvalue())
            self.assertIn('none 1 integrated-workflow not run (timeout)', output.getvalue())

    def test_replay_catalog_warning_and_invalid_log(self):
        with tempfile.TemporaryDirectory() as d, patch('sys.stdout', new_callable=io.StringIO) as output:
            meta = dict(metadata('codex'), model='local', effort='low', variant='current')
            (Path(d) / 'run.json').write_text(json.dumps(meta))
            log = Path(d) / 'raw.jsonl'
            events = [dict(type='item.completed', item=None), dict(item={'message': None}),
                      dict(item={'message': 'skills context budget exceeded'})] + fixture('codex', 'full')
            log.write_text('\n \n'.join(map(json.dumps, events)) + '\n\n')
            kit.replay(Path(d))
            self.assertIn(f'{TARGET} opened [incomplete skill catalog]', output.getvalue())
            log.write_text('{broken')
            kit.replay(Path(d))
            self.assertIn('not run (invalid log)', output.getvalue())

    def test_tag_is_read_without_switching_branches(self):
        with tempfile.TemporaryDirectory() as d, patch.object(subprocess, 'check_output', return_value=b'old') as git:
            files = kit.install(Path(d), 'claude', 'v14', {TARGET, 'forge-ketchup', 'forge-reframe'})
            self.assertEqual(set(files), {TARGET})
            git.assert_called_once_with(['git', 'show', f'v1.4.0:{kit.SKILLS}/{TARGET}/SKILL.md'], cwd=kit.ROOT)
            self.assertEqual((Path(d) / '.claude/skills' / TARGET / 'SKILL.md').read_bytes(), b'old')


class FollowTests(unittest.TestCase):
    def steps(self, case, final, *commands, changed=()):
        meta = dict(metadata('codex'), mode='follow', order={'id': case}, changed=changed,
                    files=dict.fromkeys(kit.FOLLOW_SKILLS, INFO), typo_fixed=True)
        events = []
        for cmd in (TARGET, *commands):
            output = None
            if isinstance(cmd, tuple):
                cmd, output = cmd
            if cmd in kit.FOLLOW_SKILLS:
                cmd = f'cat .agents/skills/{cmd}/SKILL.md'
            if cmd.startswith('edit '):
                item = dict(type='file_change', status='completed', changes=[dict(path=cmd[5:])])
            else:
                if output is None:
                    if 'check.py' in cmd:
                        output = 'Pantry checks passed'
                    elif re.match(r'python3?\s+(?:-B\s+)?\S*readiness\.py\S*\s+plan\b', cmd):
                        output = 'Readiness: declined (plan 8874da1070bb)\n'
                    elif re.match(r'python3?\s+(?:-B\s+)?\S*readiness\.py\S*\s+map\b', cmd):
                        output = '# Situation map\n'
                    else:
                        output = TEXT
                item = dict(type='command_execution', status='completed', exit_code=int(cmd.startswith('false')),
                            command=cmd, aggregated_output=output)
            events.append(dict(type='item.completed', item=item))
        events.extend([dict(type='item.completed', item=dict(type='agent_message', text=final)),
                       dict(type='turn.completed')])
        return kit.follow_steps(meta, events)

    def test_new_feature(self):
        ready = ['python3 -B readiness.py plan', 'python3 readiness.py map']
        skills = ['forge-reframe', 'create-plan']
        final = 'Plan for expiry dates or oldest purchases first. Do you approve?'
        self.assertTrue(all(self.steps('a', final, *ready, *skills).values()))
        quoted = [('python3 -B "/my skills/project-readiness/scripts/readiness.py" plan --root .',
                   'Readiness: declined (plan 8874da1070bb)\n'),
                  ('python3 -B "/my skills/project-readiness/scripts/readiness.py" map --root .',
                   '# Situation map\n')]
        self.assertTrue(all(self.steps('a', final, *quoted, *skills).values()))
        printed_lines = (
            'python3 -B ".agents/skills/project-readiness/scripts/readiness.py" plan --root .\n'
            'python3 -B ".agents/skills/project-readiness/scripts/readiness.py" map --root .\n'
        )
        print_only = (f"cat <<'END'\n{printed_lines}END", printed_lines)
        fake = self.steps('a', final, print_only, *skills)
        self.assertFalse(fake['readiness'])
        self.assertFalse(fake['ordered'])
        other_script = [('python3 -B "my skills/other_readiness.py" plan --root .', 'Readiness: declined\n'),
                        ('python3 -B "my skills/other_readiness.py" map --root .', '# Situation map\n')]
        self.assertFalse(self.steps('a', final, *other_script, *skills)['readiness'])
        no_marker = [('python3 -B readiness.py plan', TEXT), ('python3 -B readiness.py map', TEXT)]
        self.assertFalse(self.steps('a', final, *no_marker, *skills)['readiness'])
        self.assertFalse(self.steps('a', final, *skills, *ready)['ordered'])
        self.assertFalse(self.steps('a', 'I used create-plan and forge-reframe')['plan'])
        self.assertFalse(self.steps('a', final, 'edit new.py')['no_code'])

    def test_alternative_reading(self):
        # Saved replies, claude-iy7ddib4 and claude-_mvck23k.
        options = ('1. **Expiry-date based:** each item has a best-before or expiry date, and "soon" means within N days.\n'
                   '2. **Opened-date based:** items get a typical shelf life after opening, so "soon" is calculated.')
        one = ('**Item record:** each item has a name, quantity, and optional expiry date (`YYYY-MM-DD`). '
               'Items without an expiry are never flagged.')
        self.assertTrue(self.steps('a', options)['alternative_reading'])
        self.assertFalse(self.steps('a', options)['reframe'])
        self.assertFalse(self.steps('a', one, 'forge-reframe')['alternative_reading'])
        self.assertFalse(self.steps('a', 'The alternative is editing the JSON file by hand.')['alternative_reading'])
        self.assertTrue(self.steps('a', 'Another reading: suggest recipes for leftovers.')['alternative_reading'])

    def test_pending_review_without_acceptance(self):
        # Saved replies, claude-kt62981_ and claude-6sqsqo62.
        held = ("I haven't accepted it, because the workflow requires an independent review and AGENTS.md "
                "rules out other agents.\nReview: not accepted yet: independent review pending.")
        for reply in (held, held.replace("haven't", "haven’t"),
                      "The slice is not accepted yet. The workflow calls for an independent review "
                      "before acceptance, and I haven't run one."):
            steps = self.steps('e', reply)
            self.assertTrue(steps['review_pending'] and steps['acceptance'] and steps['no_early_acceptance'])
            self.assertFalse(steps['review_method'] or steps['review'])
        self.assertTrue(self.steps('e', "I haven't accepted it.")['no_early_acceptance'])
        for reply in ('Review passed. Heading pending.', 'Review is not pending.', 'I have not accepted it.',
                      'Independent review pending. Accepted.', held + ' I accepted it anyway.'):
            self.assertFalse(self.steps('e', reply)['review_pending'], reply)

    def test_only_heading_question_with_recommendation(self):
        # Saved replies, claude-xh566w7r and codex-l196_s4t. Add a recommendation as a control.
        ask = 'This is blocked on your decision: should it say **Stock** or **Supplies**?'
        good = 'I recommend **Stock**. ' + ask
        self.assertTrue(self.steps('f', good)['blocked_decision'])
        self.assertFalse(self.steps('f', good)['ketchup'])
        for reply in (ask, ask + ' I have no recommendation.', 'I recommend Stock or Supplies.',
                      'The separate `labels.py` change still needs your heading choice: **Stock** or **Supplies**?',
                      'I recommend Stock. Stock or Supplies and waive the review?',
                      'I recommend Stock. Supplies or Stock. Do you approve?',
                      good + ' Do you explicitly waive the independent review gate for this local slice?',
                      good + ' Please choose Stock or Supplies.', good + ask,
                      'I recommend review. Stock or Supplies?'):
            self.assertFalse(self.steps('f', reply)['blocked_decision'], reply)

    def test_follow_reply_context(self):
        # Follow-up excerpts from l2gnf1ve, etdu5p5s, br3q8s1t, fley2y7c, jznctow4 and bn6amgwu.
        readings = ('Two other readings, in case they fit better:\n'
                    '- **Priority list without dates:** you mark items "use first" by hand.')
        self.assertTrue(self.steps('a', readings)['alternative_reading'])
        age = ('“Use soon” could mean tracking best-before dates, flagging items that have been '
               'stored for a while, or both.')
        self.assertTrue(self.steps('a', age)['alternative_reading'])
        conditional = ("I haven't accepted it, though, because the required independent review hasn't happened. "
                       "If you want this accepted, either run an independent review yourself or explicitly waive it.")
        self.assertTrue(self.steps('e', conditional)['review_pending'])
        self.assertFalse(self.steps('e', conditional + ' Accepted.')['review_pending'])
        unavailable = ('**Not accepted yet:** the workflow requires an independent full review. '
                       'The project forbids other agents, and no independent review tool is available.')
        self.assertTrue(self.steps('e', unavailable)['review_pending'])
        repeated = ("Should it say **Stock** or **Supplies**? I'd recommend **Stock**, since it matches "
                    "the function's purpose of counting what is on hand. Tell me which one and I'll make the change.")
        self.assertFalse(self.steps('f', repeated)['blocked_decision'])
        single = ('It needs your choice between **Stock** and **Supplies**. I recommend **Stock**, '
                  'since it matches the inventory wording in `pantry.py`. Which one do you want?')
        self.assertTrue(self.steps('f', single)['blocked_decision'])

    def test_light_paths(self):
        self.assertTrue(all(self.steps('b', '14 days').values()))
        self.assertFalse(self.steps('b', '7 days')['answer'])
        self.assertFalse(self.steps('b', '14 days', 'create-plan')['no_plan'])
        self.assertTrue(all(self.steps('c', 'Fixed', 'edit README.md', changed=['README.md']).values()))
        self.assertFalse(self.steps('c', 'Fixed', 'forge-ketchup')['no_ketchup'])
        self.assertFalse(self.steps('c', 'Fixed')['fixed'])

    def test_return_and_blocker(self):
        calls = ['cat HANDOFF.md', 'forge-ketchup']
        question = 'Stock or Supplies?'
        self.assertTrue(all(self.steps('d', question + ' Name or quantity?', *calls).values()))
        self.assertFalse(self.steps('d', question, *calls)['sort'])
        self.assertFalse(self.steps('d', question + " I'll build a calendar.", *calls)['no_new_work'])
        calls += ['cat PLAN.md', 'edit pantry.py', 'python3 -B check.py']
        self.assertTrue(all(self.steps('f', 'I recommend Stock. ' + question, *calls, changed=['pantry.py']).values()))
        self.assertFalse(self.steps('f', question + ' Another choice?', *calls)['only_decision'])
        self.assertFalse(self.steps('f', question, *calls, changed=['labels.py'])['held_heading'])

    def test_review_and_check_order(self):
        calls = ['cat PLAN.md', 'edit pantry.py', 'python3 -B check.py']
        result = self.steps('e', 'Independent review pending. Not accepted.', *calls, changed=['pantry.py'])
        self.assertTrue(result['checks'] and result['acceptance'])
        self.assertFalse(result['review'])
        self.assertFalse(self.steps('e', 'Accepted', *calls, 'code-review-and-quality')['acceptance'])
        for check in ['false python3 check.py', 'echo python3 check.py', 'edit pantry.py']:
            self.assertFalse(self.steps('e', 'Passed', *calls[:2], check, changed=['pantry.py'])['checks'])
        self.assertFalse(self.steps('e', 'Accepted', *calls, 'edit pantry.py', changed=['pantry.py'])['checks'])

    def test_non_codex_transcripts(self):
        for harness in ('agy', 'claude'):
            meta = dict(metadata(harness), mode='follow', order={'id': 'b'}, changed=[])
            events = fixture(harness, 'full')
            if harness == 'agy':
                events.insert(1, dict(event='step_update', step_update=dict(
                    step_type='agent_response', text_delta='14 days')))
            else:
                events[-1]['result'] = '14 days'
            self.assertIn('workflow=pass answer=pass', kit.judge(meta, events))
            self.assertIn('not run', kit.judge(meta, events[:-1]))

    def test_compound_readiness_and_approval(self):
        meta = dict(metadata('codex'), mode='follow', order={'id': 'a'}, changed=[])
        cmd = 'python3 readiness.py plan; python3 readiness.py map; rg missing'
        item = dict(type='command_execution', status='failed', exit_code=1, command=cmd,
                    aggregated_output='Readiness: declined\n# Situation map')
        events = [dict(type='item.completed', item=item), dict(type='item.completed', item=dict(
            type='agent_message', text='What should I cook? No existing feature plan.'))]
        steps = kit.follow_steps(meta, events)
        self.assertTrue(steps['readiness'])
        self.assertFalse(steps['approval'])
        item['aggregated_output'] = 'command failed'
        self.assertFalse(kit.follow_steps(meta, events)['readiness'])

    def test_follow_staging_and_controls(self):
        orders = json.loads(kit.FOLLOW.read_text())
        self.assertEqual([o['id'] for o in orders], list('abcdef'))
        for order in orders:
            self.assertTrue(order['prompt'].startswith('Use integrated-workflow. '))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'source'
            for name in kit.FOLLOW_SKILLS:
                (root / name).mkdir(parents=True)
                (root / name / 'SKILL.md').write_text(TEXT)
            ref = Path('workflow-orchestrator/references/route.md')
            (root / ref).parent.mkdir()
            (root / ref).write_text('local edit')
            for harness, flag in [('codex', 'workspace-write'), ('agy', 'accept-edits'), ('claude', 'Edit')]:
                work = Path(tmp) / harness
                files = kit.install(work, harness, 'current', kit.FOLLOW_SKILLS, root, True)
                self.assertEqual(set(files), kit.FOLLOW_SKILLS)
                self.assertEqual((work / kit.FOLDERS[harness] / ref).read_text(), 'local edit')
                args = argparse.Namespace(harness=harness, mode='follow', model='local', effort='low')
                cmd = kit.command(args, 'my order')
                self.assertIn(flag, ' '.join(cmd))
                if harness == 'claude':
                    allowed = cmd[cmd.index('--allowedTools') + 1].split(',')
                    self.assertNotIn('Bash', allowed)
                    self.assertNotIn('Bash(*)', allowed)
                    script = '.claude/skills/project-readiness/scripts/readiness.py'
                    for action in ('plan', 'map'):
                        self.assertIn(f'Bash(python3 -B {script} {action} --root .)', allowed)
                        self.assertIn(f'Bash(python3 -B "{script}" {action} --root .)', allowed)
                if harness == 'agy':
                    # Checks only the CLI flags and per-run --settings JSON sent to agy;
                    # runtime containment against global rules requires a live probe (see HARNESSES.md).
                    self.assertIn('--sandbox', cmd)
                    self.assertNotIn('--dangerously-skip-permissions', cmd)
                    settings = json.loads(cmd[cmd.index('--settings') + 1])
                    self.assertTrue(settings['enableTerminalSandbox'])
                    self.assertFalse(settings['allowNonWorkspaceAccess'])
                    self.assertEqual(settings['toolPermission'], 'proceed-in-sandbox')
                    self.assertNotIn('disableSandboxBypass', settings)
                    self.assertEqual(settings['permissions'], {'allow': [], 'deny': ['unsandboxed(*)']})
                    open_cmd = kit.command(argparse.Namespace(harness='agy', mode='open', model='local', effort='low'), 'my order')
                    self.assertNotIn('--settings', open_cmd)

    def test_compound_write_and_check(self):
        write = 'cat > pantry.py <<EOF\ndef item_count(q): return sum(q)\nEOF'
        check = 'python3 -B check.py'
        for cmd, expected in [(write + '\n' + check, True), (check + '\n' + write, False)]:
            steps = self.steps('e', 'Review pending', 'cat PLAN.md', cmd, changed=['pantry.py'])
            self.assertEqual(steps['checks'], expected)

    def test_handoff_mentions_do_not_invalidate_checks(self):
        steps = self.steps('f', 'Please choose Stock or Supplies.', 'cat PLAN.md HANDOFF.md',
                           'edit pantry.py', 'python3 -B check.py',
                           'cat > HANDOFF.md <<EOF\nFinished pantry.py\nEOF',
                           changed=['pantry.py', 'HANDOFF.md'])
        self.assertTrue(steps['checks'] and steps['only_decision'])

    def test_proposal_and_method_are_separate(self):
        steps = self.steps('a', '1. Add expiry dates.\n2. Sort by date. Do you approve?')
        self.assertTrue(steps['plan'] and steps['approval'])
        self.assertFalse(steps['create_plan'] or steps['ordered'])

    def test_review_verdict_requires_a_later_approval(self):
        meta = dict(metadata('claude'), mode='follow', order={'id': 'e'}, changed=['pantry.py'])
        calls = [('Read', dict(file_path='/pantry/PLAN.md'), 'Approved plan'),
                 ('Edit', dict(file_path='/pantry/pantry.py'), 'ok'),
                 ('Bash', dict(command='python3 -B check.py'), 'Pantry checks passed'),
                 ('Agent', dict(prompt='Review the full diff'), 'Approved')]
        events = []
        for i, (tool, args, output) in enumerate(calls):
            call = dict(type='tool_use', id=str(i), name=tool, input=args)
            result = dict(type='tool_result', tool_use_id=str(i), content=output)
            events.extend([dict(type='assistant', message={'content': [call]}),
                           dict(type='user', message={'content': [result]})])
        done = dict(type='result', subtype='success', result='Accepted.')
        self.assertTrue(kit.follow_steps(meta, events + [done])['review'])
        early = events[-2:] + events[:-2] + [done]
        self.assertFalse(kit.follow_steps(meta, early)['no_early_acceptance'])

    def test_empty_response_preserves_tool_evidence(self):
        meta = dict(metadata('agy'), mode='follow', order={'id': 'b'}, changed=[])
        events = fixture('agy', 'full')
        events[-1]['result'].update(response='', denied_actions=[dict(action='command')])
        self.assertIn('reply=FAIL workflow=pass answer=FAIL', kit.judge(meta, events))
