import unittest

from scan_theme_colors import normalize


class HexColorTest(unittest.TestCase):
    def test_short_forms_match_their_long_forms(self):
        for short, full in [('#AbC', '#aabbcc'), ('#123F', '#112233ff')]:
            with self.subTest(short=short):
                self.assertEqual(normalize(short), normalize(full))

    def test_different_alpha_values_are_not_equal(self):
        self.assertNotEqual(normalize('#abcf'), normalize('#aabbcc00'))
