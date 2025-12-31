# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the terminal_based_code_editor Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# terminal_based_code_editor - Syntax highlighting for at least Python
#                   Line numbers, search and save support
#                   Skills: curses library, text buffers, state management
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# test_buffer MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
from buffer import TextBuffer


# --------------------------------------------------
# text buffer
# --------------------------------------------------
class TextBuffer(unittest.TestCase):
    def test_insert_and_delete(self):
        b = TextBuffer(["abc"])
        b.col = 3
        b.insert_char("d")
        self.assertEqual(b.lines[0], "abcd")
        b.delete_char()
        self.assertEqual(b.lines[0], "abc")
    
    def test_merge_lines_on_backspace(self):
        b = TextBuffer(["hello", "world"])
        b.row = 1
        b.col = 0
        b.delete_char()
        self.assertEqual(b.lines, ["helloworld"])
