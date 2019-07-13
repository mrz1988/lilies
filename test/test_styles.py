import unittest
from lilies.style.colors import get, rgb_to_hsl, hsl_to_rgb, Color


class TestStyles(unittest.TestCase):
    def setUp(self):
        pass

    def test_get_returns_color(self):
        result = get("deepskyblue4b")
        self.assertIsInstance(result, Color)

    def test_get_return_none_for_invalid(self):
        result = get("nonsense")
        self.assertIsNone(result)

    def test_blank_color_isreset(self):
        color = Color()
        self.assertTrue(color.isreset())

    def test_color_equality(self):
        color1 = Color(rgb=(1, 2, 3))
        color2 = Color(rgb=(1, 2, 3))
        self.assertEqual(color1, color2)

    def test_color_inequality(self):
        color1 = Color(rgb=(1, 2, 3))
        color2 = Color(rgb=(1, 2, 4))
        self.assertNotEqual(color1, color2)

    def test_color_hashing_equality(self):
        color1 = Color(rgb=(1, 2, 3))
        color2 = Color(rgb=(1, 2, 3))
        self.assertEqual(hash(color1), hash(color2))

    def test_color_hashing_inequality(self):
        color1 = Color(rgb=(1, 2, 3))
        color2 = Color(rgb=(1, 2, 4))
        self.assertNotEqual(hash(color1), hash(color2))

    def test_color_hashing_works_with_hsl(self):
        color1 = Color(hsl=(23, 100, 10))
        color2 = Color(hsl=(23, 100, 10))
        color3 = Color(hsl=(20, 10, 100))
        self.assertEqual(hash(color1), hash(color2))
        self.assertNotEqual(hash(color1), hash(color3))

    # These tests are a little finicky with preloaded colors
    # mainly because of bad rounding when converting to HSL.
    # The colors don't cleanly map back and forth to any
    # accuracy unfortunately, but simple colors are decent.
    def test_rgb_to_hsl(self):
        color = get("aqua")
        hsl = rgb_to_hsl(*color.rgb)

        self.assertAlmostEqual(color.hsl[0], hsl[0])
        self.assertAlmostEqual(color.hsl[1], hsl[1])
        self.assertAlmostEqual(color.hsl[2], hsl[2])

    def test_hsl_to_rgb(self):
        color = get("aqua")
        rgb = hsl_to_rgb(*color.hsl)

        self.assertAlmostEqual(color.rgb[0], rgb[0])
        self.assertAlmostEqual(color.rgb[1], rgb[1])
        self.assertAlmostEqual(color.rgb[2], rgb[2])
