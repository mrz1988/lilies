from .detect import (
    detect,
    NO_COLOR,
    ANSI8,
    ANSI8_OPEN,
    ANSI16,
    AIXTERM,
    ANSI256,
    FULL_RGB,
    WIN32,
)
from .base import DefaultTerminal
from .ansi8 import Ansi8Terminal
from .ansi8open import Ansi8OpenTerminal
from .aixterm import AixTerminal
from .ansi16 import Ansi16Terminal
from .ansi256 import Ansi256Terminal


_term = None


def get_terminal():
    global _term
    if _term is not None:
        return _term

    term_type = detect()
    if term_type == ANSI8:
        _term = Ansi8Terminal()
    elif term_type == ANSI8_OPEN:
        _term = Ansi8OpenTerminal()
    elif term_type == ANSI16:
        _term = Ansi16Terminal()
    elif term_type == AIXTERM:
        _term = AixTerminal()
    elif term_type == ANSI256:
        _term = Ansi256Terminal()
    elif term_type == FULL_RGB:
        # FIXME
        _term = Ansi256Terminal()
    elif term_type == WIN32:
        # FIXME
        _term = DefaultTerminal()
    elif term_type == NO_COLOR:
        _term = DefaultTerminal()
    else:
        _term = DefaultTerminal()

    return _term
