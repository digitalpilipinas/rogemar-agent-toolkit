"""Tests for swiftui-expert-skill trace helper scripts without requiring Xcode."""
import os
from pathlib import Path
import signal
import subprocess
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'plugins/rogemar-agent-toolkit/skills/swiftui-expert-skill/scripts'
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

if not SCRIPTS.is_dir():  # core-only package omits the swift pack
    raise unittest.SkipTest('swiftui-expert-skill not packaged')
from instruments_parser import xctrace  # noqa: E402


def _completed(returncode: int, stdout: bytes = b'<trace-toc/>', stderr: bytes = b''):
    return subprocess.CompletedProcess(
        args=['xctrace', 'export'],
        returncode=returncode,
        stdout=stdout,
        stderr=stderr,
    )


class XctraceRetryTests(unittest.TestCase):
    trace = Path('/tmp/sample.trace')

    def test_succeeds_on_first_attempt_without_sleep(self):
        with patch.object(xctrace.subprocess, 'run', return_value=_completed(0, b'ok')) as run_mock, \
                patch.object(xctrace.time, 'sleep') as sleep_mock:
            self.assertEqual(xctrace._run_export(self.trace, ['--toc']), b'ok')
        self.assertEqual(run_mock.call_count, 1)
        sleep_mock.assert_not_called()

    def test_retries_transient_crash_signals_and_recovers(self):
        sigsegv = -int(signal.SIGSEGV)
        for sequence, expected_sleeps in (
            ([_completed(sigsegv, stderr=b'segv'), _completed(0, b'ok')], [1.0]),
            ([_completed(sigsegv), _completed(sigsegv), _completed(0, b'ok')], [1.0, 2.0]),
            ([-int(signal.SIGABRT), 0], [1.0]),
        ):
            results = [item if isinstance(item, subprocess.CompletedProcess) else _completed(item, b'ok')
                       for item in sequence]
            with self.subTest(codes=[r.returncode for r in results]):
                with patch.object(xctrace.subprocess, 'run', side_effect=results) as run_mock, \
                        patch.object(xctrace.time, 'sleep') as sleep_mock:
                    self.assertEqual(xctrace._run_export(self.trace, ['--toc']), b'ok')
                self.assertEqual(run_mock.call_count, len(results))
                self.assertEqual([call.args[0] for call in sleep_mock.call_args_list], expected_sleeps)

    def test_stops_after_three_crash_attempts_with_stderr(self):
        sigsegv = -int(signal.SIGSEGV)
        results = [_completed(sigsegv, stderr=b'boom') for _ in range(3)]
        with patch.object(xctrace.subprocess, 'run', side_effect=results) as run_mock, \
                patch.object(xctrace.time, 'sleep') as sleep_mock:
            with self.assertRaises(RuntimeError) as ctx:
                xctrace._run_export(self.trace, ['--toc'])
        self.assertEqual(run_mock.call_count, 3)
        self.assertEqual([call.args[0] for call in sleep_mock.call_args_list], [1.0, 2.0])
        self.assertIn('after 3 attempts', str(ctx.exception))
        self.assertIn(f'exit code {sigsegv}', str(ctx.exception))
        self.assertIn('boom', str(ctx.exception))

    def test_does_not_retry_termination_signals(self):
        for sig in (signal.SIGTERM, signal.SIGINT, signal.SIGKILL):
            code = -int(sig)
            with self.subTest(signal=sig.name, code=code):
                results = [_completed(code, stderr=b'terminated'), _completed(0, b'unexpected')]
                with patch.object(xctrace.subprocess, 'run', side_effect=results) as run_mock, \
                        patch.object(xctrace.time, 'sleep') as sleep_mock:
                    with self.assertRaises(RuntimeError) as ctx:
                        xctrace._run_export(self.trace, ['--toc'])
                self.assertEqual(run_mock.call_count, 1)
                sleep_mock.assert_not_called()
                self.assertIn('after 1 attempt ', str(ctx.exception))
                self.assertIn(f'exit code {code}', str(ctx.exception))
                self.assertIn('terminated', str(ctx.exception))

    def test_crash_then_termination_reports_actual_attempt_count(self):
        sigsegv = -int(signal.SIGSEGV)
        sigterm = -int(signal.SIGTERM)
        results = [
            _completed(sigsegv, stderr=b'crash'),
            _completed(sigterm, stderr=b'cancelled'),
            _completed(0, b'unexpected'),
        ]
        with patch.object(xctrace.subprocess, 'run', side_effect=results) as run_mock, \
                patch.object(xctrace.time, 'sleep') as sleep_mock:
            with self.assertRaises(RuntimeError) as ctx:
                xctrace._run_export(self.trace, ['--toc'])
        self.assertEqual(run_mock.call_count, 2)
        self.assertEqual([call.args[0] for call in sleep_mock.call_args_list], [1.0])
        self.assertIn('after 2 attempts', str(ctx.exception))
        self.assertIn(f'exit code {sigterm}', str(ctx.exception))

    def test_positive_exit_codes_are_not_retried(self):
        for sequence, expected_calls in (
            ([_completed(1, stderr=b'bad args'), _completed(0, b'unexpected')], 1),
            ([_completed(-int(signal.SIGSEGV)), _completed(2, stderr=b'missing trace'), _completed(0)], 2),
        ):
            with self.subTest(codes=[r.returncode for r in sequence]):
                with patch.object(xctrace.subprocess, 'run', side_effect=sequence) as run_mock, \
                        patch.object(xctrace.time, 'sleep'):
                    with self.assertRaises(RuntimeError) as ctx:
                        xctrace._run_export(self.trace, ['--toc'])
                self.assertEqual(run_mock.call_count, expected_calls)
                self.assertIn('xctrace export failed', str(ctx.exception))


class AnalyzeTraceEntrypointTests(unittest.TestCase):
    def test_help_runs_under_isolated_and_safe_path_modes(self):
        script = str(SCRIPTS / 'analyze_trace.py')
        for flags, extra_env in (
            (['-B', '-I'], {}),
            (['-B'], {'PYTHONSAFEPATH': '1'}),
        ):
            env = dict(os.environ, **extra_env)
            result = subprocess.run(
                [sys.executable, *flags, script, '--help'],
                capture_output=True,
                text=True,
                env=env,
                timeout=15,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('--trace', result.stdout)


if __name__ == '__main__':
    unittest.main()
