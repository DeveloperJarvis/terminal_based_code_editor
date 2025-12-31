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
# editor MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import curses
from buffer import TextBuffer
from state import EditorState
from file_manager import load_file, save_file


def run(stdscr, filename=None):
    curses.curs_set(1)
    stdscr.keypad(True)
    buf = TextBuffer(
        load_file(filename) if filename else None
    )
    state = EditorState(filename)

    while True:
        stdscr.clear()
        h, w = stdscr.getmaxyx()

        for i, line in enumerate(buf.lines[:h - 1]):
            stdscr.addstr(
                i, 0, f"{i+1:4} {line}"[:w - 1]
            )
        
        stdscr.addstr(h - 1, 0, state.status[:w - 1])
        
        cursor_y = min(buf.row, h - 2)
        cursor_x = min(buf.col + 5, w - 1)

        stdscr.move(cursor_y, cursor_x)

        stdscr.refresh()
        key = stdscr.getch()
        state.status = f"key_pressed: {key}"

        if key in (17, ord('q'), ord('Q')):   # Ctrl + Q
            break
        elif key == 19 and state.filename:  # Ctrl + S
            save_file(state.filename, buf.lines)
            state.status = "Saved"
        elif key in (10, 13):
            buf.insert_newline()
            state.modified = True
        elif key in (curses.KEY_BACKSPACE, 127, 0):
            buf.delete_char()
            state.modified = True
        elif 32 <= key <= 126:
            buf.insert_char(chr(key))
            state.modified = True
        elif key == curses.KEY_UP:
            buf.move_cursor(-1, 0)
        elif key == curses.KEY_DOWN:
            buf.move_cursor(1, 0)
        elif key == curses.KEY_LEFT:
            buf.move_cursor(0, -1)
        elif key == curses.KEY_RIGHT:
            buf.move_cursor(0, 1)


def main():
    import sys
    curses.wrapper(
        run, sys.argv[1] if len(sys.argv) > 1 else None
    )


if __name__ == "__main__":
    main()
