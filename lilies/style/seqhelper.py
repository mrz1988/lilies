from ..terminal import color_modes
from .styles import Style


def compile_sequences(*seq):
    characters = set()
    for sequence in seq:
        characters.update(sequence)
    return ''.join(characters)


def fg_color_seq(color, term):
    if term.color_support == color_modes.ANSI8:
        return ansi8_fg_seq(color)
    elif term.color_support == color_modes.ANSI16_BOLD:
        return ansi16_bold_fg_seq(color)
    elif term.color_support == color_modes.ANSI16_PURE:
        return ansi16_fg_seq(color)
    elif term.color_support == color_modes.ANSI256:
        return ansi256_fg_seq(color)
    elif term.color_support == color_modes.FULL_RGB:
        return true_fg_seq(color)
    return []


def bg_color_seq(color, term):
    pass


def style_seq(style, term):
    pass

