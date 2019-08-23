from .base import DefaultTerminal
from . import ansicodes
from .exceptions import UnsupportedColorException
from ..style.colors import Color
from ..style.styles import Style
from ..style.palette import get_color

BLACK = get_color("black")
RED = get_color("maroon")
GREEN = get_color("green")
YELLOW = get_color("olive")
BLUE = get_color("navy")
PURPLE = get_color("purple")
CYAN = get_color("teal")
GRAY = get_color("silver")


class Ansi8Terminal(DefaultTerminal):
    """
    An 8-color ansi terminal
    """

    def __init__(self):
        self.supported_colors = [
            Color(),
            BLACK,
            RED,
            GREEN,
            YELLOW,
            BLUE,
            PURPLE,
            CYAN,
            GRAY,
        ]
        self.supported_attrs = []
        self.fg_colormap = {
            None: [],
            Color(): [ansicodes.NOCOLOR],
            BLACK: [ansicodes.BLACK],
            RED: [ansicodes.RED],
            GREEN: [ansicodes.GREEN],
            YELLOW: [ansicodes.YELLOW],
            BLUE: [ansicodes.BLUE],
            PURPLE: [ansicodes.MAGENTA],
            CYAN: [ansicodes.CYAN],
            GRAY: [ansicodes.LIGHTGRAY],
        }
        self.bg_colormap = {}
        for key in self.fg_colormap:
            val = self.fg_colormap[key]
            bgcodes = map(ansicodes.fg_to_bg, val)
            self.bg_colormap[key] = bgcodes

    def configure_style(self, style):
        """
        Configure the style for this terminal
        """
        if style.fg.isreset():
            fg = Color()
        else:
            fg = self._hsl_to_color(*style.fg.hsl)
        if style.bg.isreset():
            bg = Color()
        else:
            bg = self._hsl_to_color(*style.bg.hsl)

        def issupported(style):
            return style in self.supported_attrs

        attrs = filter(issupported, style.attrs)
        return Style(fg, bg, attrs)

    def encode_sequence(self, style_diff):
        self.assert_compatible_stylediff(style_diff)
        fg_codes = self._fg_codes(style_diff.fg)
        bg_codes = self._bg_codes(style_diff.bg)
        attr_codes = self._attr_codes(style_diff.attrs)
        fg_seq = "".join(map(ansicodes.esc, fg_codes))
        bg_seq = "".join(map(ansicodes.esc, bg_codes))
        attr_chars = map(ansicodes.esc, attr_codes)
        attr_seq = "".join(attr_chars)
        return attr_seq + fg_seq + bg_seq

    def _fg_codes(self, fg_color):
        ansi = self.fg_colormap.get(fg_color)
        if ansi is None:
            raise UnsupportedColorException()
        return ansi

    def _bg_codes(self, bg_color):
        return map(ansicodes.fg_to_bg, self._fg_codes(bg_color))

    def _attr_codes(self, attrs):
        return []

    def _hsl_to_color(self, h, s, l):
        # grayscale, low saturation
        if s < 10:
            return BLACK if l < 20 else GRAY

        # higher saturation, go by hue
        if h < 30 or h > 345:
            return RED
        if h < 65:
            return YELLOW
        if h < 145:
            return GREEN
        if h < 215:
            return CYAN
        if h < 260:
            return BLUE
        return PURPLE
