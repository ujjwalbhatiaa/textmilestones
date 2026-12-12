import unittest

from textmilestones import milestones


class MilestoneTests(unittest.TestCase):
    def test_multiple_milestones_on_one_line(self):
        self.assertEqual(list(milestones(['a b c d e'], 2)), [(2, 1), (4, 1)])

    def test_blank_lines_count_as_lines_not_words(self):
        self.assertEqual(list(milestones(['one', '', 'two three'], 2)), [(2, 3)])

    def test_apostrophes_and_unicode_letters(self):
        self.assertEqual(list(milestones(['l’été café don\'t'], 1)), [(1, 1), (2, 1), (3, 1)])

    def test_invalid_step(self):
        with self.assertRaises(ValueError):
            list(milestones(['text'], 0))

    def test_below_first_milestone(self):
        self.assertEqual(list(milestones(['one'], 10)), [])
