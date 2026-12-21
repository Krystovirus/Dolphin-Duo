# SPDX-License-Identifier: GPL-2.0-or-later
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from master import compare_git
from master import candidate

OLD, NEW = 'a' * 40, 'b' * 40


def resolve(ref=NEW, status='ahead', merge_base=OLD, run=12, code=260903981):
    return candidate(OLD, code, run, ref + '\trefs/heads/master\n',
                     lambda *args: status == 'ahead' and merge_base == OLD)


class MasterUpdate(unittest.TestCase):
    def test_forward(self):
        self.assertEqual(resolve(), (NEW, '260903993', 'master-bbbbbbbbbb-duo.12'))

    def test_same_revision(self):
        self.assertEqual(resolve(OLD)[0], OLD)

    def test_real_history(self):
        with tempfile.TemporaryDirectory() as repo:
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()
            git("init", "-q")
            git("config", "uploadpack.allowFilter", "true")
            def commit(label):
                git("-c", "user.name=Duo", "-c", "user.email=ci@example.invalid",
                    "commit", "-q", "--allow-empty", "-m", label)
                return git("rev-parse", "HEAD")
            a, b = commit("first"), commit("second")
            git("checkout", "--detach", "-q", a)
            c = commit("divergent")
            with patch("master.UPSTREAM", repo):
                self.assertTrue(compare_git(a, b))
                with self.assertRaises(subprocess.CalledProcessError):
                    compare_git(b, c)

    def test_abort(self):
        for args in [dict(status='behind'), dict(status='diverged'), dict(merge_base=NEW),
                     dict(run=0), dict(code=2099999999), dict(ref='x'*40),
                     dict(ref=NEW+'\trefs/heads/master\n'+NEW)]:
            with self.subTest(**args), self.assertRaises(ValueError):
                resolve(**args)


if __name__ == '__main__':
    unittest.main()
