import os
import sys
import platform
import subprocess
from builtins import object

from . import color_modes


class TerminalProperties(object):
    def __init__(
        self, name, color_support, allow_bold, allow_styles, use_colorama
    ):
        self.name = name
        self.color_support = color_support
        self.allow_bold = allow_bold
        self.allow_styles = allow_styles
        self.use_colorama = use_colorama
        self.encoding = sys.stdout.encoding


NO_COLOR = TerminalProperties(
    "Colorless mode",
    color_modes.NONE,
    allow_bold=False,
    allow_styles=False,
    use_colorama=False,
)


ANSI8 = TerminalProperties(
    "ANSI 8 color compatibility mode",
    color_modes.ANSI8,
    allow_bold=False,
    allow_styles=False,
    use_colorama=False,
)


# Colorama will intercept these characters
# And properly display them in windows terminals.
WIN32 = TerminalProperties(
    "Windows compatibility mode",
    color_modes.ANSI16_PURE,
    allow_bold=False,
    allow_styles=False,
    use_colorama=True,
)


# By default, this uses the older ANSI16 definition
# that abused the BOLD sequence to make more colors.
# Because of that, we should block other callers from
# using the 'bold' sequence for actual bolding.
# Other styles should be ok (underline, italic),
# since the terminal should just hide them if it
# can't support them...
ANSI16 = TerminalProperties(
    "ANSI 16 color (bold abuse) mode",
    color_modes.ANSI16_BOLD,
    allow_bold=False,
    allow_styles=True,
    use_colorama=False,
)


# Sometimes we don't want to actually enforce 16 colors,
# but callers can force them by using 'bold' if they want.
# This is the safest to use for terminals that probably
# support 16 color ANSI using BOLD, but we don't want to
# blindly set BOLD for fear that the console will
# actually display the text as bold...
ANSI8_OPEN = TerminalProperties(
    "ANSI 8/16 color compatibility mode",
    color_modes.ANSI8,
    allow_bold=True,
    allow_styles=True,
    use_colorama=False,
)


# aixterm should support the extended 16 ANSI colors,
# so we don't have to do any weird magic. In this case,
# allow bold, underline, italic, whatever, and if
# the terminal doesn't support it they should just
# do nothing.
AIXTERM = TerminalProperties(
    "ANSI 16 color aixterm mode",
    color_modes.ANSI16_PURE,
    allow_bold=True,
    allow_styles=True,
    use_colorama=False,
)


# Most somewhat modern terminals should fall in here.
ANSI256 = TerminalProperties(
    "8-bit (256 color) mode",
    color_modes.ANSI256,
    allow_bold=True,
    allow_styles=True,
    use_colorama=False,
)


# Most really modern terminals should fall in here
FULL_RGB = TerminalProperties(
    "True color mode",
    color_modes.FULL_RGB,
    allow_bold=True,
    allow_styles=True,
    use_colorama=False,
)


# Credit to https://github.com/timofurrer/colorful
# for forming the foundation that this is built upon.
def properties():
    if not sys.stdout.isatty():
        return NO_COLOR

    # Check colorterm env for modern
    # terminal settings
    colorterm = os.environ.get("COLORTERM")
    if colorterm:
        if colorterm in {"truecolor", "24bit"}:
            return FULL_RGB
        if colorterm in {"8bit"}:
            return ANSI256

    termprogram = os.environ.get("TERM_PROGRAM")
    if termprogram:
        if termprogram in {"iTerm.app", "Hyper"}:
            return FULL_RGB
        if termprogram in {"Apple_Terminal"}:
            return ANSI256

    term = os.environ.get("TERM")
    if term:
        if "screen-256" in term or "xterm-256" in term:
            return ANSI256
        if "vt100" in term:
            return ANSI16
        if term in {"screen", "xterm", "color", "ansi", "cygwin", "linux"}:
            return ANSI8_OPEN

    if "Windows" in platform.system():
        return _get_windows_color()

    if "aixterm" in term or "xterm-16" in term:
        return AIXTERM

    if term in {"dumb"}:
        return NO_COLOR

    termcolors = _try_get_termcolors()
    if termcolors:
        return termcolors

    # fuck it, most terms should be 8 color...
    return ANSI8


def _get_windows_color():
    # detect cygwin/conemu?
    release = platform.release().split(".")
    if release[0] == "10":
        # Windows10 started to add real color support.
        # Detect if this version is up to date
        micro_ver = int(release[2])
        if micro_ver > 10586:
            return FULL_RGB if micro_ver > 14931 else ANSI256

    return WIN32


def _try_get_termcolors():
    try:
        result = subprocess.check_output(["tput", "colors"])
        termcolors = int(result.strip())
    except Exception:
        return None

    if termcolors >= 256:
        # Honestly, if this is more than 256,
        # we can't be sure if it's truecolor.
        # There are some weird terminals out there,
        # including 4352 color support?
        return ANSI256
    if termcolors >= 16:
        # sadly I can't be certain that this will
        # properly support bright colors?
        return ANSI8_OPEN
    if termcolors >= 8:
        return ANSI8
    return NO_COLOR
