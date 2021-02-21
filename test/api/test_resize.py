#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
import unittest
from lilies import grow, wilt, resize
from lilies.objects.lilyblock import LilyBlock
from lilies.objects.lilystring import InvalidInputError, LilyStringError
from lilies.style.parse import InvalidStyleError


class TestResize(unittest.TestCase):
    def setUp(self):
        self.strings = [
            "hello",
            "dfDfEEFdfaC",
            "Mister John",
            "mr. jOhn",
            "iSn't it",
            "comma,separated,values",
            "trailing,comma,",
            ",",
        ]
        self.block_str = os.linesep.join(self.strings)

    def test_resize(self):
        pass

    def _(self):
        one = "12345678901234567890"
        one_at_10chars_no_elipsis = one[:10]
        one_at_10chars_w_elipsis = one[:8] + ".."
        one_at_40chars_left = one + (" " * 20)
        one_at_40chars_right = (" " * 20) + one
        one_at_40chars_center = (" " * 10) + one + (" " * 10)

        p_one = grow(one, "red")
        self.assertEqual(one, wilt(p_one.resize(20)))
        self.assertEqual(one, wilt(p_one.resize(20, justify="center")))
        self.assertEqual(one, wilt(p_one.resize(20, add_elipsis=True)))
        self.assertEqual(one_at_10chars_no_elipsis, wilt(p_one.resize(10)))
        self.assertEqual(
            one_at_10chars_w_elipsis, wilt(p_one.resize(10, add_elipsis=True))
        )
        self.assertEqual(
            one_at_40chars_left, wilt(p_one.resize(40, justify="left"))
        )
        self.assertEqual(
            one_at_40chars_right, wilt(p_one.resize(40, justify="right"))
        )
        self.assertEqual(
            one_at_40chars_center, wilt(p_one.resize(40, justify="center"))
        )

        # test garbage justification throws error
        with self.assertRaises(InvalidInputError):
            p_one.resize(40, justify="garbage")

        # test garbage left fill color throws error
        with self.assertRaises(InvalidStyleError):
            p_one.resize(40, justify="center", l_fill_styl="garbage")

        # test garbage right fill color throws error
        with self.assertRaises(InvalidStyleError):
            p_one.resize(40, justify="center", r_fill_styl="garbage")

        # test garbage elipsis color throws error
        with self.assertRaises(InvalidStyleError):
            p_one.resize(10, elipsis_styl="garbage", add_elipsis=True)

        # test making too short causes error
        with self.assertRaises(LilyStringError):
            p_one.resize(1, add_elipsis=True)

    def test_resize_block_horiz_larger(self):
        control_group = [
            "hello                  ",
            "dfDfEEFdfaC            ",
            "Mister John            ",
            "mr. jOhn               ",
            "iSn't it               ",
            "comma,separated,values ",
            "trailing,comma,        ",
            ",                      ",
        ]
        control = os.linesep.join(control_group)
        block = LilyBlock(self.block_str)
        result = resize(block, width=23)
        self.assertEqual(control, wilt(result))

    def test_resize_block_vert_top_larger(self):
        control_group = [
            "hello",
            "dfDfEEFdfaC",
            "Mister John",
            "mr. jOhn",
            "iSn't it",
            "comma,separated,values",
            "trailing,comma,",
            ",",
            " ",
            " ",
            " ",
        ]
        control = os.linesep.join(control_group)
        block = LilyBlock(self.block_str)
        result = resize(block, height=11, align="top")
        self.assertEqual(control, wilt(result))

    def test_resize_block_vert_bottom_larger(self):
        control_group = [
            " ",
            " ",
            "hello",
            "dfDfEEFdfaC",
            "Mister John",
            "mr. jOhn",
            "iSn't it",
            "comma,separated,values",
            "trailing,comma,",
            ",",
        ]
        control = os.linesep.join(control_group)
        block = LilyBlock(self.block_str)
        result = resize(block, height=10, align="bottom")
        self.assertEqual(control, wilt(result))

    def test_resize_block_vert_center_larger(self):
        control_group = [
            " ",
            " ",
            "hello",
            "dfDfEEFdfaC",
            "Mister John",
            "mr. jOhn",
            "iSn't it",
            "comma,separated,values",
            "trailing,comma,",
            ",",
            " ",
            " ",
            " ",
        ]
        control = os.linesep.join(control_group)
        block = LilyBlock(self.block_str)
        result = resize(block, height=13, align="center left")
        self.assertEqual(control, wilt(result))

    def test_resize_block_vert_top_smaller(self):
        control_group = [
            "hello",
            "dfDfEEFdfaC",
            "Mister John",
            "mr. jOhn",
            "iSn't it",
            "comma,separated,values",
        ]
        control = os.linesep.join(control_group)
        block = LilyBlock(self.block_str)
        result = resize(block, height=6, align="top")
        self.assertEqual(control, wilt(result))

    def test_resize_block_vert_bottom_smaller(self):
        control_group = [
            "dfDfEEFdfaC",
            "Mister John",
            "mr. jOhn",
            "iSn't it",
            "comma,separated,values",
            "trailing,comma,",
            ",",
        ]
        control = os.linesep.join(control_group)
        block = LilyBlock(self.block_str)
        result = resize(block, height=7, align="bottom")
        self.assertEqual(control, wilt(result))

    def test_resize_block_vert_center_smaller(self):
        control_group = [
            "dfDfEEFdfaC",
            "Mister John",
            "mr. jOhn",
            "iSn't it",
            "comma,separated,values",
        ]
        control = os.linesep.join(control_group)
        block = LilyBlock(self.block_str)
        result = resize(block, height=5, align="center left")
        self.assertEqual(control, wilt(result))
