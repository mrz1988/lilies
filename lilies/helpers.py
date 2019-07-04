from .base import LilyBase
from .lilyblock import LilyBlock
from .lilystring import LilyString

def wilt(s):
    if isinstance(s, LilyBase):
        return s.wilt()
    else:
        return str(s)


def grow(s, *args, **kwargs):
    if isinstance(s, LilyBase):
        return s
    elif not hasattr(s, '__iter__'):
        return LilyBlock(s, *args, **kwargs)
    else:
        return LilyString(s, *args, **kwargs)