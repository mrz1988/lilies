from builtins import object
from colorama import init
from colorama.initialise import deinit, reinit


def on_start():
    init()


def on_exit():
    deinit()


class ColoramaDisabled(object):
    def __init__(self):
        pass

    def __enter__(self):
        deinit()

    def __exit__(self, t, v, tb):
        reinit()


no_colorama = ColoramaDisabled()
