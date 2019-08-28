from builtins import int, super

from ..style import Color, Style
from .exceptions import UnsupportedColorException
from .ansi8 import Ansi8Terminal
from . import ansicodes


class TrueColorTerminal(Ansi8Terminal):
    """
    An ANSI-sequence based truecolor terminal
    """

    def __init__(self):
        super().__init__()
        self.supported_attrs = []

    def configure_style(self, style):

        # TODO: Factor these out
        def issupported(style):
            return style in self.supported_attrs

        attrs = filter(issupported, style.attrs)
        attrs = [attr for attr in attrs]
        return Style(style.fg, style.bg, attrs)

    def assert_compatible_color(self, color):
        if color == Color():
            return
        for val in color.rgb:
            if not isinstance(val, int):
                msg = "color must have integer rgb values: rgb{clr}".format(
                    clr=color.rgb
                )
                raise UnsupportedColorException(msg)

    def _build_fg_codes(self, fg_color):
        if fg_color is None:
            return []
        if fg_color == Color():
            return [ansicodes.NOCOLOR]
        (r, g, b) = fg_color.rgb
        formatted = "38;2;{r};{g};{b}".format(r=r, g=g, b=b)
        return [formatted]

    def _build_bg_codes(self, bg_color):
        if bg_color is None:
            return []
        if bg_color == Color():
            return [ansicodes.fg_to_bg(ansicodes.NOCOLOR)]
        (r, g, b) = bg_color.rgb
        formatted = "48;2;{r};{g};{b}".format(r=r, g=g, b=b)
        return [formatted]
