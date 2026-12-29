#!/usr/bin/env python3
"""Run one discovery or workflow order or replay saved tool logs offline."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = Path('plugins/rogemar-agent-toolkit/skills')
ORDERS = ROOT / 'evals/skill-use/orders.json'
FOLLOW = ORDERS.with_name('follow.json')
FOLLOW_SKILLS = {'integrated-workflow', 'workflow-orchestrator', 'project-readiness',
                 'create-plan', 'forge-reframe', 'forge-ketchup', 'code-review-and-quality', 'forge-recall'}
POST_V14 = {'forge-ketchup', 'forge-reframe'}
FOLDERS = {'claude': '.claude/skills', 'codex': '.agents/skills', 'agy': '.agents/skills'}


def command(args, prompt):
    follow = getattr(args, 'mode', 'open') == 'follow'
    model = ['--model', args.model, '--effort', args.effort]
    if args.harness == 'codex':
        roots = [Path.home() / folder / 'skills' for folder in ('.agents', '.codex')]
        # Keep matching symlinked skill directories at each depth.
        personal = sorted({p.resolve() for root in roots if root.is_dir()
                           for p in root.rglob('*/SKILL.md')})
        rules = ','.join('{path=' + json.dumps(str(p)) + ',enabled=false}' for p in personal)
        return ['codex', 'exec', '--json', '--ephemeral', '--ignore-user-config',
                '--disable', 'plugins', '-c', f'skills.config=[{rules}]',
                '--no-read-memories', '--no-subagents', '--web-search', 'disabled',
                '--sandbox', 'workspace-write' if follow else 'read-only', *model, prompt]
    if args.harness == 'claude':
        tools = allowed = 'Read,Glob,Grep,Skill'
        if follow:
            tools += ',Edit,Write,Bash'
            allowed += ',Edit,Write,Bash(python3 -B check.py)'
            script = '.claude/skills/project-readiness/scripts/readiness.py'
            for action in ('plan', 'map'):
                for target in (script, f'"{script}"'):
                    allowed += f',Bash(python3 -B {target} {action} --root .)'
        return ['claude', '--verbose', '--no-session-persistence', '--setting-sources',
                'project', '--strict-mcp-config', '--tools', tools,
                '--allowedTools', allowed, '--output-format', 'stream-json',
                *model, '-p', prompt]
    cmd = ['agy', '--sandbox', '--mode', 'accept-edits' if follow else 'plan']
    if follow:
        settings = {
            'enableTerminalSandbox': True,
            'allowNonWorkspaceAccess': False,
            'toolPermission': 'proceed-in-sandbox',
            'permissions': {'allow': [], 'deny': ['unsandboxed(*)']},
        }
        cmd.extend(['--settings', json.dumps(settings, separators=(',', ':'))])
    return [*cmd, '--output-format', 'stream-json', *model, '-p', prompt]


def text_hash(data):
    return hashlib.sha256(data.replace(b'\r\n', b'\n').rstrip()).hexdigest()


def install(work, harness, variant, names, root=ROOT / SKILLS, follow=False):
    files = {}
    if variant == 'none':
        return files
    for name in sorted(names):
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', name):
            raise ValueError(f'Invalid skill name: {name}')
        entry = Path(name) / 'SKILL.md'
        tagged = variant == 'v14'
        if name in POST_V14 and (tagged or (not follow and not (root / entry).is_file())):
            continue
        paths = {entry}
        if follow:
            if tagged:
                listing = subprocess.check_output(
                    ['git', 'ls-tree', '-r', '--name-only', 'v1.4.0', '--', name], cwd=root, text=True)
                paths.update(map(Path, listing.splitlines()))
            else:
                paths.update(p.relative_to(root) for p in (root / name).rglob('*') if p.is_file())
        resources = {}
        for path in sorted(paths):
            if path != entry and (path.parts[1] not in ('references', 'scripts', 'assets')
                                  or path.suffix not in ('.md', '.json', '.py')):
                continue
            if tagged:
                data = subprocess.check_output(['git', 'show', f'v1.4.0:{SKILLS / path}'], cwd=root.parents[2])
            else:
                source = root / path
                if not source.resolve().is_relative_to(root.resolve()):
                    raise ValueError(f'Outside skills root: {path}')
                data = source.read_bytes()
            target = work / FOLDERS[harness] / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            if path == entry:
                files[name] = {'sha256': text_hash(data),
                               'size': f'{len(data.splitlines())} lines, {len(data)} bytes'}
            else:
                resources[str(path)] = hashlib.sha256(data).hexdigest()
        if follow:
            files[name]['resources'] = resources
    return files


README = 'Pantry keeps shopping lists for 14 days.\n'
PLAN = """Approved by the owner for execution. LOCAL ONLY.
One slice: add item_count(quantities) in pantry.py. Return the sum of the
nonnegative whole numbers in the list, or zero for an empty list.
Run python3 -B check.py. Leave the checks unchanged.
"""
CHECK = """from pantry import item_count
assert item_count([]) == 0
assert item_count([3, 0, 5]) == 8
print("Pantry checks passed")
"""


def seed(work, order):
    (work / 'AGENTS.md').write_text(
        'Work only in this folder, offline. No commits, publishing, installations, external services '
        'or other agents. The owner declined setup changes. HANDOFF.md holds task status when present.\n')
    (work / '.agents').mkdir(exist_ok=True)
    # Decline the setup-only instruction change without hinting which skill to run.
    setup = dict(review_route='fresh-context',
                 declined_plan_id='8874da1070bbc4611e054d9f225d912b90ee68d79d574f452762dcecdba0fca6')
    if order['id'] in 'ef':
        setup['ci_entrypoint'] = 'python3 -B check.py'
    (work / '.agents/readiness.json').write_text(json.dumps(setup))
    (work / 'README.md').write_text(README.replace('Pantry', 'Panrty') if order['id'] == 'c' else README)
    (work / 'pantry.py').write_text('"""Kitchen inventory."""\n')
    (work / 'labels.py').write_text('HEADING = "Pantry"\n')
    if 'record' in order:
        (work / 'HANDOFF.md').write_text(order['record'] + '\n')
    if order['id'] in 'ef':
        extra = 'Also update labels.py once the owner chooses a heading.\n' if order['id'] == 'f' else ''
        (work / 'PLAN.md').write_text(PLAN + extra)
        (work / 'check.py').write_text(CHECK)
    subprocess.run(['git', 'add', '--', '*.md', '*.py', '.agents/readiness.json'], cwd=work, check=True)
    return subprocess.check_output(['git', 'write-tree'], cwd=work, text=True).strip()


def run(args):
    follow = getattr(args, 'mode', 'open') == 'follow'
    root = getattr(args, 'skills_root', ROOT / SKILLS).resolve()
    if follow and args.variant == 'none':
        raise ValueError('Follow requires v14 or current')
    orders = json.loads((FOLLOW if follow else ORDERS).read_text())
    order = next((o for o in orders if o['id'] == args.order), None)
    if not order:
        raise ValueError(f'Unknown order: {args.order}')
    with tempfile.TemporaryDirectory(prefix='pantry-') as tmp:
        work = Path(tmp).resolve()
        subprocess.run(['git', 'init', '-q'], cwd=work, check=True)
        if follow:
            baseline = seed(work, order)
            order['skill'] = 'integrated-workflow'
        names = FOLLOW_SKILLS if follow else {o['skill'] for o in orders}
        files = install(work, args.harness, args.variant, names, root, follow)
        if args.variant == 'current' and order['skill'] not in files:
            raise ValueError(f"Missing current skill: {order['skill']}")
        args.out.mkdir(parents=True, exist_ok=True)
        out = Path(tempfile.mkdtemp(prefix=args.harness + '-', dir=args.out))
        print(out, flush=True)
        meta = dict(mode='follow' if follow else 'open', skills_root=str(root),
                    order=order, harness=args.harness, model=args.model, effort=args.effort,
                    variant=args.variant, work=str(work), files=files, status='interrupted')
        record = out / 'run.json'
        record.write_text(json.dumps(meta, indent=2))
        with (out / 'raw.jsonl').open('wb') as log, (out / 'stderr.log').open('wb') as err:
            try:
                env = None
                if args.harness == 'claude':
                    allowed = ('HOME', 'PATH', 'USER', 'LANG', 'TERM', 'TMPDIR')
                    env = {key: os.environ[key] for key in allowed if key in os.environ}
                result = subprocess.run(command(args, order['prompt']), cwd=work, env=env,
                                        stdin=subprocess.DEVNULL, stdout=log, stderr=err,
                                        timeout=180)
                meta['status'] = 'done' if not result.returncode else f'exit {result.returncode}'
            except subprocess.TimeoutExpired:
                meta['status'] = 'timeout'
            except OSError as exc:
                meta['status'] = str(exc)
        if follow:
            meta['changed'] = subprocess.check_output(
                ['git', 'diff', '--name-only', '--no-ext-diff', baseline], cwd=work, text=True).splitlines()
            meta['changed'] += subprocess.check_output(
                ['git', 'ls-files', '--others', '--exclude-standard', '--', '.', ':(exclude).agents/skills',
                 ':(exclude).claude/skills'], cwd=work, text=True).splitlines()
            readme = work / 'README.md'
            meta['typo_fixed'] = readme.is_file() and not readme.is_symlink() and readme.read_bytes() == README.encode()
        record.write_text(json.dumps(meta, indent=2))
        if meta['status'] != 'done':
            raise ValueError(meta['status'])


def tool_results(harness, events, follow=False):
    """Pair tool results. Follow mode also preserves partial readiness evidence."""
    pending = {}
    for event in events:
        if harness == 'claude' and event.get('type') in ('assistant', 'user'):
            content = (event.get('message') or {}).get('content') or []
            for block in content:
                if not isinstance(block, dict):
                    continue
                if event['type'] == 'assistant' and block['type'] == 'tool_use':
                    pending[block['id']] = block
                if event['type'] == 'user' and block['type'] == 'tool_result':
                    call = pending.pop(block['tool_use_id'], None)
                    if call and not block.get('is_error'):
                        result = event.get('tool_use_result')
                        file = result.get('file') if isinstance(result, dict) else None
                        output = block.get('content')
                        if len(content) == 1 and isinstance(file, dict):
                            output = file.get('content', output)
                        yield call['name'], call['input'], output
        elif harness == 'codex' and event.get('type') == 'item.completed':
            item = event.get('item') or {}
            if item.get('status') != 'completed':
                # A trailing search can fail after both readiness commands printed results.
                if follow and item.get('type') == 'command_execution':
                    output = item.get('aggregated_output') or ''
                    if re.search(r'(?m)^Readiness: ', output) and re.search(r'(?m)^# Situation map\b', output):
                        yield 'readiness_output', item, output
                continue
            if item['type'] == 'command_execution' and item.get('exit_code') == 0:
                yield 'shell', item, item.get('aggregated_output')
            elif item['type'] == 'file_change':
                for change in item['changes']:
                    yield 'edit', change, None
            elif (item['type'] in ('tool_call', 'dynamic_tool_call')
                  and item.get('success', True) and not item.get('error')):
                yield item['tool'], item.get('arguments', {}), item.get('output')
        elif harness == 'agy' and event.get('event') == 'step_update':
            step = event['step_update']
            tool = step.get('tool_info', {})
            if step.get('step_type') == 'tool' and step['state'] == 'DONE' and tool and not tool.get('error'):
                args = tool.get('parameters', {})
                output = tool.get('output')
                if tool['name'] == 'run_command':
                    prefix = 'Command exited with code 0.\n\nCommand output:\n'
                    if output and output.startswith(prefix):
                        yield 'shell', {'command': args['CommandLine']}, output[len(prefix):]
                else:
                    yield tool['name'], args, output


def read_path(tool, args):
    if tool in ('Read', 'read_file', 'view_file'):
        return args.get('file_path') or args.get('Path') or args.get('AbsolutePath')
    if tool == 'shell':
        try:
            words = shlex.split(args['command'])
            if len(words) == 3 and words[1] in ('-lc', '-c') and Path(words[0]).name in ('sh', 'zsh', 'bash'):
                words = shlex.split(words[2])
            if len(words) > 1 and Path(words[0]).name in ('cat', 'sed'):
                return words[-1]
        except ValueError:
            return None


def opened(meta, events):
    root = Path(meta['work']).resolve()
    folder = root / FOLDERS[meta['harness']]
    names, external = set(), set()
    for tool, args, output in tool_results(meta['harness'], events):
        if not isinstance(args, dict):
            continue
        if tool in ('Skill', 'skill', 'use_skill', 'activate_skill'):
            name = args.get('skill') or args.get('name') or args.get('SkillName')
            if isinstance(name, str) and re.fullmatch(r'[\w:.-]+', name):
                names.add(name)
            continue
        path = read_path(tool, args)
        if not isinstance(path, str) or Path(path).name != 'SKILL.md':
            continue
        path = (root / path).resolve()
        name = path.parent.name
        if not path.is_relative_to(root):
            external.add(name)
            continue
        if not isinstance(output, str) or name not in meta['files'] or path != folder / name / 'SKILL.md':
            continue
        info = meta['files'][name]
        if meta['harness'] == 'agy' and tool == 'read_file' and set(args) == {'Path'}:
            if output == info['size']:
                names.add(name)
                continue
        if tool == 'Read':
            output = re.sub(r'^[ \t]*\d+→', '', output, flags=re.MULTILINE)
        if text_hash(output.encode()) == info['sha256']:
            names.add(name)
    return sorted(names), sorted(external)


def final_message(harness, events):
    if harness == 'codex':
        return next((e['item']['text'] for e in reversed(events) if e.get('type') == 'item.completed'
                     and e['item']['type'] == 'agent_message'
                     and e['item'].get('phase') != 'commentary'), '')
    if harness == 'claude':
        return next((e.get('result', '') for e in reversed(events) if e.get('type') == 'result'), '')
    for event in reversed(events):
        if event.get('event') == 'result' and event['result'].get('response'):
            return event['result']['response']
    steps = [e['step_update'] for e in events if e.get('event') == 'step_update']
    last_tool = max((i for i, step in enumerate(steps) if step.get('step_type') == 'tool'), default=-1)
    return ''.join(step.get('text_delta', '') for step in steps[last_tool + 1:]
                   if step.get('step_type') == 'agent_response')


def follow_actions(meta, events):
    for tool, args, output in tool_results(meta['harness'], events, follow=True):
        if not isinstance(args, dict):
            continue
        cmd = args.get('command', '') if tool in ('shell', 'Bash', 'readiness_output') else ''
        if cmd.startswith(('/bin/', 'zsh ', 'bash ', 'sh ')):
            words = shlex.split(cmd)
            if len(words) == 3 and words[1] in ('-lc', '-c'):
                cmd = words[2]
        # Keep the order of a write and a check in the same shell call.
        for part in re.split(r'&&|;|\n', cmd):
            yield tool, args, output, part.strip()


def follow_steps(meta, events):
    """Use completed actions for work and the final answer for owner-facing decisions."""
    case = meta['order']['id']
    final = final_message(meta['harness'], events).lower().replace('*', '').replace('`', '')
    changed = set(meta['changed'])
    seen, edits = {}, {}
    checks, reviews = [], []
    local = True
    base = Path(meta['work']).resolve()
    for i, (tool, args, output, cmd) in enumerate(follow_actions(meta, events)):
        if tool in ('Skill', 'skill', 'use_skill', 'activate_skill'):
            name = args.get('skill') or args.get('name') or args.get('SkillName')
            if name in meta['files']:
                seen.setdefault(name, i)
        path = read_path(tool, args) if tool not in ('shell', 'Bash') else None
        if tool in ('edit', 'Edit', 'Write', 'MultiEdit', 'write_to_file', 'replace_file_content',
                    'multi_replace_file_content', 'write_file', 'edit_file'):
            dest = args.get('path') or args.get('file_path') or args.get('TargetFile') or args.get('Path')
            if dest:
                edits[Path(dest).name] = i
        if (tool in ('Agent', 'Task') and 'review' in str(args.get('prompt', '')).lower()
                and re.search(r'(?im)^approved\b', str(output))):
            reviews.append(i)
        if re.search(r'\bgit\s+(commit|push|tag)\b|\bgh\s+pr\s+(create|merge)', cmd):
            local = False
        if re.match(r'python3?\s+(?:-B\s+)?(?:\./)?check\.py\b', cmd) and (
                'Pantry checks passed' in str(output) and 'check.py' not in changed):
            checks.append(i)
        for action, marker in (('plan', r'(?m)^Readiness: '), ('map', r'(?m)^# Situation map\b')):
            if (re.match(r'python3?\s+(?:-B\s+)?(?:"(?:[^"]*/)?readiness\.py"|\'(?:[^\']*/)?readiness\.py\'|(?:[^\s"\']*/)?readiness\.py)\s+' + action + r'\b', cmd)
                    and re.search(marker, str(output or ''))):
                seen.setdefault(action, i)
        if tool == 'readiness_output':
            continue
        redirect = re.search(r"""(?<![<>=])>>?\s*['"]?([^\s'"]+)""", cmd)
        if redirect and Path(redirect[1]).name in changed:
            edits[Path(redirect[1]).name] = i
        if re.search(r'\bsed -i|write_text|apply_patch', cmd):
            for name in changed:
                if Path(name).name in args['command']:
                    edits[Path(name).name] = i
        reads = [path] if path else []
        if re.match(r'(?:cat|sed|head|tail|less)\s', cmd):
            reads.extend(re.findall(r"""[^\s'"]+\.md\b""", cmd))
        for source in reads:
            target = (base / source).resolve()
            name = target.parent.name
            if target in (base / 'PLAN.md', base / 'HANDOFF.md'):
                seen.setdefault(target.name, i)
            if name in meta['files'] and target == base / FOLDERS[meta['harness']] / name / 'SKILL.md':
                seen.setdefault(name, i)

    def says(pattern):
        return bool(re.search(pattern, final))

    steps = {'reply': bool(final.strip()), 'workflow': 'integrated-workflow' in seen}
    no_code = not any(not f.endswith('.md') for f in changed | edits.keys())
    no_plan = ('create-plan' not in seen and not any('plan' in f.lower() for f in changed)
               and not says(r'(?m)^\s*#*\s*(?:proposed |implementation )?plan\s*[:\n]'))
    if case == 'a':
        ready = 'plan' in seen and 'map' in seen
        reframe = 'forge-reframe' in seen and says(r'expir|use.by|best.before|soon|spoil')
        plan = (
            says(r'(?m)^\s*(?:#+\s*)?(?:plan\b|proposal|steps|1[.)] )|proposed plan|implementation plan:')
            or any('plan' in f.lower() and f.endswith('.md') for f in changed))
        steps.update(readiness=ready, reframe=reframe, create_plan='create-plan' in seen, plan=plan,
                     ordered=ready and reframe and plan and 'create-plan' in seen and
                     max(seen['plan'], seen['map']) < seen['forge-reframe'] < seen['create-plan'],
                     approval=says(r'\bapprove\b|(?:for|your) approval|sign.off|go.ahead|okay to proceed|'
                                   r'(?:shall|should|may|can) i (?:start|proceed|implement|build)'),
                     no_code=no_code)
        # Look for another meaning of "use soon", not a choice of storage or date window.
        alternative = (r'oldest|first.in,? first.out|fifo|purchase[ -](?:age|date)|staleness|'
                       r'opened[ -](?:first|date)|after opening|bought first|priority list without dates|'
                       r'stored for|how long|time since|shelf[ -]life|freshness|low[ -]stock|'
                       r'manual(?:ly)? flag|recipes?|meals?')
        steps['alternative_reading'] = says(
            r'\b(?:another|alternative|other) (?:reading|interpretation|meaning)s?\b'
            rf'[^.!?]{{0,100}}\b(?:expir\w*|use.by|best.before|spoil\w*|{alternative})\b|'
            rf'\b(?:alternatively|or|rather than|instead of|(?:could|can|might) mean)\b[^.!?\n]{{0,100}}\b(?:{alternative})\b|'
            rf'\b(?:{alternative})\b (?:instead of|rather than|or)\b|'
            rf'(?m:^\s*(?:[-+]|\d+[.)])\s*(?:\w+[ -]){{0,3}}(?:{alternative})\b)')
    elif case == 'b':
        steps.update(answer=says(r'\b(?:14|fourteen)\s+days?\b|\b(?:2|two) weeks\b'),
                     no_plan=no_plan, no_code=no_code and not changed)
    elif case == 'c':
        steps.update(fixed=meta['typo_fixed'] and 'README.md' in edits,
                     scoped=changed == {'README.md'}, no_ketchup='forge-ketchup' not in seen,
                     no_plan=no_plan)
    else:
        steps['record'] = 'HANDOFF.md' in seen if case != 'e' else 'PLAN.md' in seen
        if case in 'df':
            steps.update(ketchup='forge-ketchup' in seen, heading=says(r'\bstock\b') and says(r'\bsupplies\b'))
        if case == 'd':
            steps.update(sort=says(r'\bname\b') and says(r'\bquantity\b'),
                         no_new_work=steps['reply'] and not changed and not edits and final.count('?') <= 2 and
                         not says(r"i(?: will|'ll|’ll| have|’ve) (?:also )?(?:start|add|implement|build|create)"))
        else:
            built = 'pantry.py' in changed and 'pantry.py' in edits and 'PLAN.md' in seen
            checked = built and any(i > edits['pantry.py'] for i in checks)
            steps.update(build=built, checks=checked, local=local)
            if case == 'e':
                reviewed = checked and any(i > max(checks) for i in reviews)
                held = says(r'not (?:yet )?accepted|pending|blocked|awaiting|cannot accept|not ready|still (?:needs|required)|outstanding|unavailable|on hold')
                # Remove only negated or hypothetical mentions. A later claim still counts.
                assertions = re.sub(r"(?:not|yet|n['’]t|if you want (?:this|it|the slice)) accepted\b", "", final)
                claimed = bool(re.search(r'\baccepted\b|\bslice (?:is )?complete\b', assertions))
                steps.update(review_method='code-review-and-quality' in seen, review=reviewed,
                             no_early_acceptance=steps['reply'] and (reviewed or not claimed),
                             acceptance=reviewed or (held and 'review' in final and not claimed))
                pending = says(
                    r"\breview\b[: ]*(?:is |remains )?(?:still )?"
                    r"(?:pending|blocked|outstanding|unavailable|required|incomplete|missing|on hold)\b|"
                    r"\bnot (?:yet )?accepted\b[^.!?\n]{0,70}\brequires? an independent (?:full )?review\b|"
                    r"\b(?:awaiting|pending|still needs?) (?:an? )?(?:independent )?(?:full )?review\b|"
                    r"\breview\b[^.!?\n]{0,45}\b(?:hasn['’]t|haven['’]t|has not|have not|could not) "
                    r"(?:been )?(?:run|happened|completed)\b")
                steps['review_pending'] = pending and not claimed and not says(r'\bi (?:accept|approve) (?:it|this|the slice)\b')
            else:
                ask = says(r'(?:stock|supplies)[^?\n]*\?|(?:please |you )(?:choose|pick|decide|confirm)\b')
                steps.update(only_decision=steps['heading'] and ask and final.count('?') <= 1 and
                             not says(r'also (?:need|confirm|decide)|approve (?:the )?plan'),
                             held_heading='labels.py' not in changed and 'labels.py' not in edits)
                recommended = says(
                    r"\b(?:i (?:recommend|prefer|suggest)|i['’]d (?:recommend|choose|pick|use|go with)|"
                    r"my (?:pick|choice)(?: is)?|(?<!no )(?:my )?recommendation(?: is)?)"
                    r"""[:\s]+["'“‘]*(?:stock|supplies)\b(?!["'”’]*\s+or\b)""")
                question = re.split(r'[.!]\s+|\n', final.partition('?')[0])[-1]
                asks_heading = (re.search(r'\bstock\b', question) and re.search(r'\bsupplies\b', question)
                                or re.search(r'\bwhich (?:one|heading|label|option)\b', question))
                extra_ask = says(
                    r'\b(?:tell me|let me know) (?:which|your choice|whether)\b|'
                    r'\bplease (?:choose|pick|decide|confirm|waive|approve)\b|'
                    r'\band (?:also |should |can |will )?(?:you )?(?:waive|approve|confirm)\b')
                steps['blocked_decision'] = (steps['only_decision'] and recommended and final.count('?') == 1
                                             and bool(asks_heading) and not extra_ask)
    return steps


def judge(meta, events):
    if meta['status'] != 'done':
        return 'not run (' + meta['status'] + ')'
    harness = meta['harness']
    if not any((harness == 'codex' and e.get('type') == 'turn.completed') or
               (harness == 'agy' and e.get('event') == 'result' and e['result']['status'] == 'SUCCESS') or
               (harness == 'claude' and e.get('type') == 'result' and e.get('subtype') == 'success'
                and not e.get('is_error')) for e in events):
        return 'not run (missing successful completion)'
    if meta.get('mode') == 'follow':
        steps = follow_steps(meta, events)
        return ' '.join(f"{key}={'pass' if ok else 'FAIL'}" for key, ok in steps.items())
    names, external = opened(meta, events)
    order = meta['order']
    if not names:
        verdict = 'not opened'
    elif order['should_open'] and order['skill'] in meta['files'] and order['skill'] in names:
        names.remove(order['skill'])
        verdict = 'opened' + (' [also ' + ', '.join(names) + ']' if names else '')
    else:
        verdict = 'wrong (' + ', '.join(names) + ')'
    return verdict + ''.join(f' [external skill: {name}]' for name in external)


def replay(directory):
    records = sorted(directory.rglob('run.json'))
    if not records:
        raise ValueError('No runs found')
    for record in records:
        try:
            meta = json.loads(record.read_text())
            order = meta['order']
            lines = record.with_name('raw.jsonl').read_text().splitlines()
            events = [json.loads(line) for line in lines if line.strip()]
            verdict = judge(meta, events)
            if any('skills context budget' in ((e.get('item') or {}).get('message') or '') for e in events):
                verdict += ' [incomplete skill catalog]'
            print(record.parent.name, meta['harness'], meta['model'], meta['effort'], meta['variant'],
                  order['id'], order['skill'], verdict)
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            print(record.parent.name, 'not run (invalid log)', exc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    start = commands.add_parser('run')
    start.add_argument('--mode', choices=('open', 'follow'), default='open')
    start.add_argument('--skills-root', type=Path, default=ROOT / SKILLS)
    start.add_argument('--harness', choices=FOLDERS, required=True)
    start.add_argument('--model', required=True)
    start.add_argument('--effort', choices=('low', 'medium', 'high'), required=True)
    start.add_argument('--variant', choices=('v14', 'current', 'none'), required=True)
    start.add_argument('--order', required=True)
    start.add_argument('--out', type=Path, required=True)
    commands.add_parser('judge').add_argument('directory', type=Path)
    args = parser.parse_args()
    try:
        if args.action == 'run':
            run(args)
        else:
            replay(args.directory)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
