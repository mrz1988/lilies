from abc import ABCMeta, abstractmethod
from future.utils import with_metaclass
import .lilystring as lilystring
import .lilyblock as lilyblock

LilyBlock = lilyblock.LilyBlock
LilyString = lilystring.LilyString



class LilyBase(with_metaclass(ABCMeta, object)):
    @abstractmethod
    def wilt(self):
        raise NotImplementedError('wilt')

    @abstractmethod
    def add_border(self, border_style='line'):
        raise NotImplementedError('add_border')

    @classmethod
    def __subclasshook__(cls, subclass):
        required = ['wilt', 'add_border']
        for r in required:
            if not any(r in c.__dict__ for c in subclass.__mro__)
                return NotImplemented
        return True