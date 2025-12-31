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
# test_search MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
from search import search_forward


# --------------------------------------------------
# test search
# --------------------------------------------------
class TestSearch(unittest.TestCase):
    def test_found(self):
        lines = ["abc", "def", "ghi"]
        self.assertEqual(search_forward(lines, "def"),
                         (1, 0))
    
    def test_not_found(self):
        self.assertIsNone(search_forward(["abc"], "x"))
