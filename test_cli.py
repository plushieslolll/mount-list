import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('mount-list.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_input_boundaries(self):
        self.check([], 'dev /a\\011b ext4 rw', 'rw ext4 /a\tb')
        self.check([], 'dev /a\\134011b ext4 ro', 'ro ext4 /a\\011b')

    def test_json_lines(self):
        args = ['--jsonl', '--readonly']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='disk /a\\040b ext4 ro',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'path': '/a b', 'filesystem': 'ext4', 'readonly': True}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['--readonly'], 'a / ext4 rw 0 0', '')
        self.check([], 'd /a\\040b x ro 0 0', 'ro x /a b')

if __name__ == '__main__':
    unittest.main()
