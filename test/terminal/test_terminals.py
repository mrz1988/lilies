import pytest

from lilies.style.colors import Color
from lilies.style.styles import StyleDiff, Style
from lilies.style.palette import get_color, rgb
from lilies.terminal.ansi8 import (
    Ansi8Terminal,
    BLACK,
    RED,
    YELLOW,
    GREEN,
    CYAN,
    BLUE,
    PURPLE,
    GRAY,
)
from lilies.terminal.ansi8open import Ansi8OpenTerminal
from lilies.terminal.ansi256 import Ansi256Terminal
from lilies.terminal.exceptions import (
    UnsupportedColorException,
    UnsupportedAttributeException,
)


# Terminals
ANSI8 = Ansi8Terminal()
ANSI8OPEN = Ansi8OpenTerminal()
ANSI256 = Ansi256Terminal()


# Colors
CORAL = get_color("lightcoral")
NEARCORAL = rgb(255, 130, 140)
MAROON = get_color("maroon")


@pytest.mark.parametrize(
    "term,incolor,outcolor",
    [
        (ANSI8, CORAL, MAROON),
        (ANSI8OPEN, CORAL, MAROON),
        (ANSI256, CORAL, CORAL),
        (ANSI256, NEARCORAL, CORAL),
    ],
)
def test_fg_colors_are_configured(term, incolor, outcolor):
    style = Style(incolor)
    result = term.configure_style(style)
    assert outcolor == result.fg


@pytest.mark.parametrize(
    "term,incolor,outcolor",
    [
        (ANSI8, CORAL, MAROON),
        (ANSI8OPEN, CORAL, MAROON),
        (ANSI256, CORAL, CORAL),
        (ANSI256, NEARCORAL, CORAL),
    ],
)
def test_bg_colors_are_configured(term, incolor, outcolor):
    style = Style(bg=incolor)
    result = term.configure_style(style)
    assert outcolor == result.bg


@pytest.mark.parameterize(
    "term,inattrs,outattrs", [(ANSI8, ["bold", "underline"], [])]
)
def test_attrs_are_configured(term, inattrs, outattrs):
    style = Style(attrs=inattrs)
    result = term.configure_style(style)
    assert outattrs == result.attrs


@pytest.mark.parameterize("term,color", [(ANSI8, CORAL)])
def test_bad_fgcolors_are_incompatible(term, color):
    diff = StyleDiff(color)
    with pytest.raises(UnsupportedColorException):
        term.assert_compatible_stylediff(diff)


@pytest.mark.parameterize("term,color", [(ANSI8, CORAL)])
def test_bad_bgcolors_are_incompatible(term, color):
    diff = StyleDiff(bg=color)
    with pytest.raises(UnsupportedColorException):
        term.assert_compatible_stylediff(diff)


@pytest.mark.parameterize("term,attr", [(ANSI8, "bold")])
def test_bad_true_attrs_are_incompatible(term, attr):
    diff = StyleDiff(attrs={attr: True})
    with pytest.raises(UnsupportedAttributeException):
        term.assert_compatible_stylediff(diff)


@pytest.mark.parameterize("term,attr", [(ANSI8, "bold")])
def test_bad_false_attrs_are_incompatible(term, attr):
    diff = StyleDiff(attrs={attr: False})
    with pytest.raises(UnsupportedAttributeException):
        term.assert_compatible_stylediff(diff)


@pytest.mark.parameterize("term,color", [(ANSI8, CORAL)])
def test_encode_sequence_fails_on_bad_colors(term, color):
    diff = StyleDiff(color)
    with pytest.raises(UnsupportedColorException):
        term.encode_sequence(diff)


def test_encode_sequence_fails_on_bad_attrs(term):
    diff = StyleDiff(attrs={"bold": False})
    with pytest.raises(UnsupportedAttributeException):
        term.encode_sequence(diff)


def test_encode_sequence_properly_encodes_fg(term):
    diff = StyleDiff(get_color("maroon"))
    result = term.encode_sequence(diff)
    expected = "\033[31m"
    assert expected == result


def test_encode_sequence_properly_encodes_bg(term):
    diff = StyleDiff(bg=get_color("maroon"))
    result = term.encode_sequence(diff)
    expected = "\033[41m"
    assert expected == result


def test_encode_sequence_properly_encodes_fgreset(term):
    diff = StyleDiff(Color())
    result = term.encode_sequence(diff)
    expected = "\033[39m"
    assert expected == result


def test_encode_sequence_properly_encodes_bgreset(term):
    diff = StyleDiff(bg=Color())
    result = term.encode_sequence(diff)
    expected = "\033[49m"
    assert expected == result


def test_encode_sequence_properly_encodes_multi(term):
    diff = StyleDiff(get_color("green"), bg=Color())
    result = term.encode_sequence(diff)
    expected = "\033[32m\033[49m"
    assert expected == result


def test_encode_sequence_encodes_all_fgcolors(term):
    colors = {
        BLACK: "\033[30m",
        RED: "\033[31m",
        YELLOW: "\033[33m",
        GREEN: "\033[32m",
        CYAN: "\033[36m",
        BLUE: "\033[34m",
        PURPLE: "\033[35m",
        GRAY: "\033[37m",
    }
    for color in colors:
        diff = StyleDiff(color)
        result = term.encode_sequence(diff)
        expected = colors[color]
        assert expected == result


def test_encode_sequence_encodes_all_bgcolors(term):
    colors = {
        BLACK: "\033[40m",
        RED: "\033[41m",
        YELLOW: "\033[43m",
        GREEN: "\033[42m",
        CYAN: "\033[46m",
        BLUE: "\033[44m",
        PURPLE: "\033[45m",
        GRAY: "\033[47m",
    }
    for color in colors:
        diff = StyleDiff(bg=color)
        result = term.encode_sequence(diff)
        expected = colors[color]
        assert expected == result
