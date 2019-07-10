class UnsupportedColorException(Exception):
    """
    Raised when a color has not been properly translated
    for the terminal before attempting rendering
    """

    pass


class UnsupportedAttributeException(Exception):
    """
    Raised when an attribute is not supported by
    the current terminal but rendering was attempted
    """
