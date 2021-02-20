from lilies.terminal import Ansi8Terminal
from lilies.compiler.state_manager import CustomTerminal

with CustomTerminal(Ansi8Terminal()) as t:
    t.test()
