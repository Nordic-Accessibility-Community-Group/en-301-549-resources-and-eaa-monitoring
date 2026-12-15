"""Validate the credential boundary in the published workflow configuration."""
import json
import pathlib
import re
import subprocess
import unittest

HERE = pathlib.Path(__file__).resolve().parent
LOCAL = HERE / 'eaa-privacy-check.yml'
CHECK = LOCAL if LOCAL.exists() else HERE.parent / 'workflows/eaa-privacy-check.yml'
SIGNAL = CHECK.with_name('eaa-privacy-signal.yml')


def read_yaml(path):
    # Ruby/Psych is present on the standard GitHub-hosted Ubuntu runner and macOS.
    raw = subprocess.check_output(['ruby', '-rpsych', '-rjson', '-e',
                                  'puts JSON.generate(Psych.load_file(ARGV[0]))', str(path)])
    return json.loads(raw)


class WorkflowBoundaryTests(unittest.TestCase):
    def test_signal_has_no_permissions_checkout_or_secret(self):
        signal = read_yaml(SIGNAL)
        self.assertEqual(signal['permissions'], {})
        text = SIGNAL.read_text()
        self.assertNotIn('secrets.', text)
        self.assertNotIn('uses:', text)
        trigger = signal.get('on', signal.get('true'))['pull_request']
        self.assertEqual(trigger['branches'], ['main'])
        self.assertTrue({'opened', 'synchronize', 'reopened', 'closed'} <= set(trigger['types']))

    def test_checker_fetches_only_pinned_controller_and_verifies_release_before_key(self):
        data = read_yaml(CHECK)
        self.assertEqual(data['permissions'], {'contents': 'read'})
        self.assertNotIn('env', data)
        job = data['jobs']['check']
        self.assertEqual(job['environment'], 'privacy-gate-dispatch')
        self.assertEqual(job['runs-on'], 'ubuntu-24.04')
        self.assertIn("github.ref == 'refs/heads/main'", job['if'])
        self.assertNotIn('env', job)
        steps = job['steps']
        self.assertEqual(len(steps), 4)
        checkout, release, install, check = steps
        self.assertRegex(checkout['uses'], r'^actions/checkout@[0-9a-f]{40}$')
        self.assertEqual(checkout['with']['repository'], 'erikgustafsson/eaa-privacy-gate-control')
        pin = checkout['with']['ref']
        self.assertRegex(pin, r'^[0-9a-f]{40}$')
        self.assertFalse(checkout['with']['persist-credentials'])
        self.assertEqual(checkout['with']['fetch-depth'], 0)
        self.assertEqual(release['run'], f'git -C trusted-controller merge-base --is-ancestor {pin} refs/remotes/origin/main')
        self.assertNotIn('env', checkout)
        self.assertNotIn('env', release)
        self.assertNotIn('env', install)
        self.assertEqual(set(install), {'name', 'run'})
        self.assertEqual(install['run'],
                         'sudo apt-get update -qq\n'
                         'sudo apt-get install -y --no-install-recommends '
                         'tesseract-ocr=5.3.4-1build5 '
                         'tesseract-ocr-eng=1:4.1.0-2 '
                         'tesseract-ocr-swe=1:4.1.0-2\n')
        self.assertEqual(check['env'], {'EAA_GATE_PRIVATE_KEY': '${{ secrets.KONTROLLKOD }}', 'EAA_CONTROLLER_SHA': pin})
        self.assertEqual(check['run'], 'python3 trusted-controller/event.py')

    def test_no_pr_target_or_scheduled_execution_or_untrusted_data_loading(self):
        data = read_yaml(CHECK)
        trigger = data.get('on', data.get('true'))
        self.assertEqual(set(trigger), {'workflow_run', 'push', 'workflow_dispatch'})
        self.assertEqual(trigger['workflow_run'], {'workflows': ['EAA privacy PR signal'], 'types': ['completed']})
        self.assertEqual(trigger['push']['branches'], ['main'])
        text = CHECK.read_text()
        for forbidden in ('github.event.pull_request', 'github.event.workflow_run.head',
                          'download-artifact', 'actions/cache', 'EAA_GATE_DISPATCH_TOKEN',
                          'secrets: inherit'):
            self.assertNotIn(forbidden, text)


if __name__ == '__main__':
    unittest.main()
