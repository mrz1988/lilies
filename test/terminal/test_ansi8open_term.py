from lilies.terminal.ansi8open import Ansi8OpenTerminal
from test_ansi8_term import TestAnsi8Terminal


class TestAnsi8OpenTerminal(TestAnsi8Terminal):
    def setUp(self):
        self.term = Ansi8OpenTerminal()
