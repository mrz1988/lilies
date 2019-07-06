from abc import ABCMeta, abstractmethod
from future.utils import with_metaclass, string_types


class LilyBase(with_metaclass(ABCMeta, object)):
    @abstractmethod
    def wilt(self):
        raise NotImplementedError("wilt")

    @abstractmethod
    def _isstringish(self):
        raise NotImplementedError("_isstringish")

    @abstractmethod
    def _isblockish(self):
        raise NotImplementedError("_isblockish")

    @classmethod
    def __subclasshook__(cls, subclass):
        required = ["wilt", "_isstringish", "_isblockish"]
        for r in required:
            if not any(r in c.__dict__ for c in subclass.__mro__):
                return NotImplemented
        return True


def wilt(s):
    if isinstance(s, LilyBase):
        return s.wilt()
    else:
        return str(s)


def isstringish(obj):
    if issubclass(type(obj), LilyBase):
        # This is a hack, since for whatever reason
        # python considers LilyBase and LilyString to
        # both be instances of one another.
        return obj._isstringish()
    return isinstance(obj, (string_types,))


def assert_stringish(obj):
    if not isstringish(obj):
        raise TypeError("Expected something string-like: " + repr(obj))


def islilyblock(obj):
    return isinstance(obj, LilyBase) and obj._isblockish()


def assert_lilyblock(obj):
    if not islilyblock(obj):
        raise TypeError("Expected LilyBlock: " + repr(obj))
