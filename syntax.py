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
# syntax MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import re
import keyword


PY_KEYWORDS = set(keyword.kwlist)

def highlight_python(line):
    tokens = []
    i = 0
    while i < len(line):
        if line[i] == "#":
            tokens.append(("comment", line[i:]))
            break
        if line[i].isalpha() or line[i] == "_":
            start = i
            while i < len(line) and (line[i].isalnum()
                                     or line[i] == "_"):
                i += 1
            word = line[start:i]
            tokens.append(("keyword" if word in 
                           PY_KEYWORDS else "text", word))
        elif line[i].isdigit():
            start = i
            while i < len(line) and line[i].isdigit():
                i += 1
            tokens.append(("number", line[start:i]))
        elif line[i] in "\"'":
            quote = line[i]
            start = i
            i += 1
            while i < len(line) and line[i] != quote:
                i += 1
            i += 1
            tokens.append(("string", line[start:i]))
        else:
            tokens.append(("text", line[i]))
            i += 1
    return tokens
