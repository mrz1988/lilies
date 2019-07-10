class DefaultTerminal(object):
    """
    Default terminal with no colors at all
    """

    def __init__(self):
        pass

    def encode_sequence(self, style_diff):
        return ""
