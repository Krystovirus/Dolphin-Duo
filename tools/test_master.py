# SPDX-License-Identifier: GPL-2.0-or-later
import unittest
from master import candidate

OLD, NEW = 'a' * 40, 'b' * 40


def resolve(ref=NEW, status='ahead', merge_base=OLD, run=12, code=260903981):
    return candidate(OLD, code, run, ref + '\trefs/heads/master\n',
                     lambda *args: dict(status=status, merge_base_commit=dict(sha=merge_base)))


class MasterUpdate(unittest.TestCase):
    def test_forward(self):
        self.assertEqual(resolve(), (NEW, '260903993', 'master-bbbbbbbbbb-duo.12'))

    def test_same_revision(self):
        self.assertEqual(resolve(OLD)[0], OLD)

    def test_abort(self):
        for args in [dict(status='behind'), dict(status='diverged'), dict(merge_base=NEW),
                     dict(run=0), dict(code=2099999999), dict(ref='x'*40),
                     dict(ref=NEW+'\trefs/heads/master\n'+NEW)]:
            with self.subTest(**args), self.assertRaises(ValueError):
                resolve(**args)


if __name__ == '__main__':
    unittest.main()
