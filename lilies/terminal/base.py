from .exceptions import UnsupportedAttributeException
from .exceptions import UnsupportedColorException
from ..style.styles import Style
from ..style.colors import Color


class DefaultTerminal(object):
    """
    Default terminal with no colors at all
    """

    def __init__(self):
        self._compatible_styles = []
        self._compatible_colors = [Color()]

    def configure_style(self, style):
        # this terminal supports fucking nothing.
        # "any color you like"
        return Style()

    def assert_compatible_stylediff(self, style_diff):
        # FIXME: This doesn't account for the "off"
        # attributes, and it might be bad if we allow
        # style diffs that will attempt to turn off
        # invalid styles.
        return self.assert_compatible_style(style_diff.tostyle())

    def assert_compatible_style(self, style):
        self.assert_compatible_color(style.fg)
        self.assert_compatible_color(style.bg)
        self.assert_compatible_attrs(style.attrs)

    def assert_compatible_color(self, color):
        if color not in self._compatible_colors:
            msg = "color unsupported in this terminal: rgb{clr}".format(
                color.rgb
            )
            raise UnsupportedColorException(msg)

    def assert_compatible_attrs(self, attrs):
        for attr in attrs:
            if attr not in self._compatible_styles:
                msg = "attr unsupported in this terminal: '{attr}'".format(
                    attr
                )
                raise UnsupportedAttributeException(msg)

    def encode_sequence(self, style_diff):
        return ""
