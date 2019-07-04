import os
# FIXME: This needs to be izip_longest in 2.7
from itertools import zip_longest
from copy import deepcopy
from builtins import map
from builtins import object
from .lilystring import grow, wilt, isstringish, LilyString

def islilyblock(obj):
    return isinstance(obj, LilyBlock)


def assert_lilyblock(obj):
    if not islilyblock(obj):
        raise TypeError("Expected LilyBlock: " + repr(obj))


class LilyBlock(object):
    # What this class eventually should be:
    # An ordered set of LilyStrings that are considered to be
    # A set of "rows" in a text block. It can be thought of as
    # a multi-line string, or, even better, a 2-dimensional string.
    # This means that its length is important, and _adding_ two LilyBlocks
    # means that the second block is added to the right of the first.
    # Multiplication should work similarly.
    #
    # Expect a ton of other functionality to also just get baked in.
    #
    # What this class ISNT:
    # A way to keep track of where a specific set of text is in 2D space.
    # If you add two LilyBlocks together, expect the new LilyBlock to be
    # its own thing entirely, and not a set of two LilyBlocks.
    #
    # I plan on eventually making something like a LilyCanvas?
    # That might do some nice spacial stuff with multiple LilyBlocks.
    #
    # Oh, "width" and "height" are considered to be the cardinal dimensions
    # of this class.
    # len(LilyBlock) should really just be the AREA of the block.
    def __init__(self, rows=[], newline_char=os.linesep):
        if isstringish(rows):
            rows = rows.split(newline_char)
        if not hasattr(rows, '__iter__'):
            rows = [rows]

        self._endl = newline_char
        rows = list(map(grow, rows))

        split_rows = []
        for row in rows:
            split_rows += row.split(self._endl)
        self._rows = split_rows


    def __iter__(self):
        for row in self._rows:
            yield row

    def __add__(self, other):
        return self.concat(other)

    def __radd__(self, other):
        try:
            return other.__add__(self)
        except TypeError:
            return LilyBlock(other).__add__(self)

    def __mul__(self, other):
        if not isinstance(other, int):
            raise TypeError("can't multiply sequence by non-int")
        if other < 1:
            return LilyString()
        new = LilyBlock(self._copy_rows())
        for i in range(other - 1):
            new.concat(self)
        return new

    def __rmul__(self, other):
        return self.__mul__(other)

    def __iadd__(self, other):
        return self.__add__(other)

    def __imul__(self, other):
        return self.__mul__(other)

    def __gt__(self, other):
        return self.u_plain() > other

    def __lt__(self, other):
        return self.u_plain() < other

    def __ge__(self, other):
        return self.u_plain() >= other

    def __le__(self, other):
        return self.u_plain() <= other

    def __eq__(self, other):
        return hash(self) == hash(other)

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash(self.__str__())

    def _copy_rows(self):
        return deepcopy(self._rows)

    # This should probably implement a ton of features
    # that already exist in LilyString, but for 2 dimensions.

    # Focus more on vertical justification, etc

    def append(self, row):
        split_row = row.split(self._endl)
        rows = deepcopy(self._rows) + split_row
        return LilyBlock(list(map(grow, rows)))

    def concat(self, lilyblock, squash=False):
        assert_lilyblock(lilyblock)
        rows = self._copy_rows()
        if not squash:
            width = self.width()
            rows = [s.resize(width) for s in rows]
        other_rows = lilyblock._copy_rows()
        zipped = zip_longest(rows, other_rows, fillvalue=grow(''))
        new_rows = [r[0] + r[1] for r in zipped]
        return LilyBlock(new_rows)

    def width(self):
        return max(list(map(len, self._rows)))

    def height(self):
        return len(self._rows)

    def resize_x(self, amount, *args, **kwargs):
        rows = self._copy_rows()
        str_resize = lambda s: s.resize(amount, *args, **kwargs)
        rows = map(str_resize, rows)
        return LilyBlock(rows)

    def resize_y(self, amount, justify='top', fillchar=' '):
        if justify == 'center':
            cur_size = len(self._rows)
            delta = cur_size - amount
            top_delta = delta // 2
            resize_step1 = self.resize_y(cur_size + top_delta,
                                         'top', fillchar)
            return resize_step1.resize_y(amount, justify, fillchar)
        elif justify == 'bottom'
            trimmed_rows = self._copy_rows()[amount:]
            if len(trimmed_rows) < amount:
                if not isinstance(fillchar, LilyString):
                    color = trimmed_rows[0].get_color()
                    fillchar = grow(fillchar, color)
                trimmed_rows = [fillchar] * amount + trimmed_rows
            return LilyBlock(trimmed_rows)
        else: #assume top cause whatever
            trimmed_rows = self._copy_rows()[:amount]
            if len(trimmed_rows) < amount:
                if not isinstance(fillchar, LilyString):
                    color = trimmed_rows[-1].get_color()
                    fillchar = grow(fillchar, color)
                trimmed_rows += [fillchar] * amount
            return LilyBlock(trimmed_rows)


    def resize(self, x, y, justify_x='left', justify_y='top', **kwargs):
        x_resized = self.resize_x(x, justify=justify_x, **kwargs)
        resized = x_resized.resize_y(y, justify=justify_y, **kwargs)
        return resized
