"""Offline security tests for the main-only privacy dispatch workflow."""
import contextlib
import io
import json
import os
import pathlib
import textwrap
import unittest
from unittest.mock import patch

HERE = pathlib.Path(__file__).resolve().parent
LOCAL = HERE / 'eaa-privacy-dispatch.yml'
WORKFLOW = LOCAL if LOCAL.exists() else HERE.parent / 'workflows/eaa-privacy-dispatch.yml'
SOURCE = WORKFLOW.read_text()
CODE = textwrap.dedent(SOURCE.split('        run: |\n', 1)[1])
CODE = CODE.removeprefix("python3 - <<'PY'\n").removesuffix('PY\n')
REPO = 'erikgustafsson/en-301-549-resources-and-eaa-monitoring-testing'


class DispatchTests(unittest.TestCase):
    def environment(self):
        return {'GITHUB_REPOSITORY': REPO, 'GITHUB_REPOSITORY_ID': '1382986171',
                'GITHUB_REF': 'refs/heads/main', 'GITHUB_EVENT_NAME': 'workflow_run',
                'GITHUB_WORKFLOW_REF': REPO + '/.github/workflows/eaa-privacy-dispatch.yml@refs/heads/main',
                'EAA_GATE_DISPATCH_TOKEN': 'synthetic-credential-not-real'}

    def execute(self, changes=None, status=204, failure=False):
        env = self.environment()
        env.update(changes or {})
        output = io.StringIO()
        with patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(output):
            with patch('urllib.request.build_opener') as factory:
                if failure:
                    factory.return_value.open.side_effect = ValueError('synthetic-credential-not-real')
                factory.return_value.open.return_value.__enter__.return_value.status = status
                exit_code = 0
                try:
                    exec(compile(CODE, str(WORKFLOW), 'exec'), {})
                except SystemExit as error:
                    exit_code = error.code
                return exit_code, output.getvalue(), factory

    def test_only_fixed_destination_and_main_can_be_dispatched(self):
        code, output, factory = self.execute({'PR_TITLE': '$(steal-secret)', 'INPUT_REF': 'attacker'})
        self.assertEqual(code, 0)
        request = factory.return_value.open.call_args.args[0]
        self.assertEqual(request.full_url, 'https://api.github.com/repos/erikgustafsson/eaa-privacy-gate-control/actions/workflows/trusted-privacy.yml/dispatches')
        self.assertEqual(json.loads(request.data), {'ref': 'main'})
        self.assertNotIn('synthetic-credential', output)
        handler = factory.call_args.args[0]
        self.assertIsNone(handler.redirect_request(None, None, None, None, None, None))

    def test_untrusted_context_rejected_before_credentials_are_used(self):
        for change in [{'GITHUB_REF': 'refs/pull/42/merge'},
                       {'GITHUB_REF': 'refs/heads/attacker'},
                       {'GITHUB_EVENT_NAME': 'pull_request'},
                       {'GITHUB_EVENT_NAME': 'pull_request_target'},
                       {'GITHUB_REPOSITORY': 'attacker/fork'},
                       {'GITHUB_REPOSITORY_ID': '1'},
                       {'GITHUB_WORKFLOW_REF': REPO + '/.github/workflows/eaa-privacy-dispatch.yml@refs/heads/attacker'}]:
            with self.subTest(change=change):
                code, output, factory = self.execute(change)
                self.assertEqual(code, 1)
                factory.assert_not_called()
                self.assertNotIn('synthetic-credential', output)

    def test_missing_credential_does_not_send_request(self):
        code, output, factory = self.execute({'EAA_GATE_DISPATCH_TOKEN': ''})
        self.assertEqual(code, 1)
        factory.assert_not_called()

    def test_server_failures_never_leak_credentials_or_claim_approval(self):
        code, output, factory = self.execute(failure=True)
        self.assertEqual(code, 1)
        self.assertNotIn('synthetic-credential', output)
        self.assertIn('no privacy approval', output)

    def test_both_supported_api_response_codes(self):
        for status in (200, 204):
            self.assertEqual(self.execute(status=status)[0], 0)
        self.assertEqual(self.execute(status=302)[0], 1)

    def test_live_and_main_push_contexts_supported(self):
        live = 'Nordic-Accessibility-Community-Group/en-301-549-resources-and-eaa-monitoring'
        self.assertEqual(self.execute({'GITHUB_REPOSITORY': live,
                                      'GITHUB_REPOSITORY_ID': '887141910',
                                      'GITHUB_WORKFLOW_REF': live + '/.github/workflows/eaa-privacy-dispatch.yml@refs/heads/main'})[0], 0)
        for event in ('push', 'workflow_dispatch'):
            self.assertEqual(self.execute({'GITHUB_EVENT_NAME': event})[0], 0)


if __name__ == '__main__':
    unittest.main()
