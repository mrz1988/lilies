from .base import DefaultTerminal
from . import ansicodes
from .exceptions import UnsupportedColorException
from .exceptions import UnsupportedAttributeException
from ..style.colors import get

class Ansi8Terminal(DefaultTerminal):
    def __init__(self):
        self.supported_colors = [
            get('maroon')

        ]

    def translate_style(self, style):

    def encode_sequence(self, style_diff):
        self.assert_compatible_stylediff(style_diff)
        fg_code = self._fg_code(style_diff.fg)
        bg_code = self._bg_code(style_diff.fg)
        bg = style_diff.bg
        attrs = style_diff.attrs

        if bg is not None:
            pass

    def assert_compatible_stylediff(self, style_diff):
        return assert_compatible_style(style_diff.tostyle())

    def assert_compatible_style(self, style):
        self.assert_compatible_color(style.fg)
        self.assert_compatible_color(style.bg)
        self.assert_compatible_attrs(style.attrs)

    def assert_compatible_color(self, color):




    def _fg_code(self, fg_color):
        if fg_color is None:
            return ''

        if fg_color.isreset():
            return str(39)

        ansi = self._hsl_to_ansi(*fg_color.hsl)
        return str(ansi)

    def _bg_code(self, bg_color):
        if bg_color is None:
            return ''

        if bg_color.isreset():
            return str(49)

        ansi = self._hsl_to_ansi(*bg_color.hsl)
        return str(ansi + 10)

    def _attr_code(self, attrs):
        off_commands = []
        on_commands = []
        for attr_name in attrs:
            pass

    def _hsl_to_color(self, h, s, l):
        # grayscale, low saturation
        if s < 10:
            return ansicodes.BLACK if l < 20 else ansicodes.LIGHTGRAY

        # higher saturation, go by hue
        if h < 30 or h > 345:
            return ansicodes.RED
        if h < 65:
            return ansicodes.YELLOW
        if h < 145:
            return ansicodes.GREEN
        if h < 215:
            return ansicodes.CYAN
        if h < 260:
            return ansicodes.BLUE
        return ansicodes.MAGENTA
