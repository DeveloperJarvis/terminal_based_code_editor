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
# buffer MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# test buffer
# --------------------------------------------------
class TextBuffer:
    def __init__(self, lines=None):
        self.lines = lines if lines else [""]
        self.row = 0
        self.col = 0
    
    def insert_char(self, ch):
        line = self.lines[self.row]
        self.lines[self.row] = (line[:self.col] + ch +
                                line[self.col:])
        self.col += 1
    
    def delete_char(self):
        if self.col > 0:
            line = self.lines[self.row]
            self.lines[self.row] = (line[:self.col - 1] +
                                    line[self.col:])
            self.col -= 1
        elif self.row > 0:
            prev_len = len(self.lines[self.row - 1])
            self.lines[self.row - 1] += self.lines[
                                                self.row
                                                ]
            del self.lines[self.row]
            self.row -= 1
            self.col = prev_len
    
    def insert_newline(self):
        line = self.lines[self.row]
        self.lines[self.row] = line[:self.col]
        self.lines.insert(self.row + 1, line[self.col:])
        self.row += 1
        self.col = 0
    
    def move_cursor(self, dr, dc):
        self.row = max(0, min(self.row + dr,
                                len(self.lines) - 1))
        self.col = max(0, min(self.col + dc,
                                len(self.lines[self.row])))
