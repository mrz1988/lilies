from builtins import super

from .ansi8 import Ansi8Terminal
from .attr_mixin import AnsiAttributesMixin


class Ansi8OpenTerminal(Ansi8Terminal, AnsiAttributesMixin):
    def __init__(self):
        super().__init__()
        self.supported_attrs = ["bold", "dim", "underline"]
