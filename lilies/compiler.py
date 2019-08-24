from .style import Style
from .terminal import detect_terminal, Ansi256Terminal, DefaultTerminal


_term_override = None


def get_compiler():
    global _term_override
    if _term_override is not None:
        return LilyStringCompiler(_term_override)
    return LilyStringCompiler(detect_terminal())


class CustomTerminal(object):
    def __init__(self, terminal):
        self.terminal = terminal

    def __enter__(self):
        global _term_override
        _term_override = self.terminal

    def __exit__(self, t, v, tb):
        global _term_override
        _term_override = None


compile_all = CustomTerminal(Ansi256Terminal())
nocolor = CustomTerminal(DefaultTerminal())


class LilyStringCompiler(object):
    """
    A compiler object that will take a series of
    LilyStringPieces and compile them to display
    in a particular terminal. Designed to 'just work'
    even when the colors/styles used are not fully
    supported within the terminal environment chosen.
    """

    def __init__(self, terminal):
        self.term = terminal

    def compile(self, pieces):
        compiled_parts = []
        previous_style = Style()
        for piece in pieces:
            cur_style = self.term.configure_style(piece.style)
            diff = cur_style.diff(previous_style)
            previous_style = cur_style
            compiled_parts.append(self.term.encode_sequence(diff))
            compiled_parts.append(piece.text)
        # reset
        diff = Style().diff(previous_style)
        compiled_parts.append(self.term.encode_sequence(diff))
        return "".join(compiled_parts)
