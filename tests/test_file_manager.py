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
# test_file_manager MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
import tempfile
import os
from file_manager import save_file, load_file


# --------------------------------------------------
# test file manager
# --------------------------------------------------
class TestFileManager(unittest.TestCase):
    def test_save_and_load(self):
        with tempfile.NamedTemporaryFile(
            delete=False) as f:
            path = f.name
        save_file(path, ["a", "b"])
        self.assertEqual(load_file(path), ["a", "b"])
        os.remove(path)
