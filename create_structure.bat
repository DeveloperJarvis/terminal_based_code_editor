@echo off

REM Root directory
@REM set ROOT=terminal_based_code_editor
set ROOT=.

REM Create folders and subfolders
if not exist "%ROOT%" mkdir "%ROOT%"
if not exist "%ROOT%\tests" mkdir "%ROOT%\tests"

REM Create file if does not exist
REM Create python files
call :create_py_file "%ROOT%\editor.py"
call :create_py_file "%ROOT%\buffer.py"
call :create_py_file "%ROOT%\state.py"
call :create_py_file "%ROOT%\syntax.py"
call :create_py_file "%ROOT%\search.py"
call :create_py_file "%ROOT%\file_manager.py"

call :create_py_file "%ROOT%\tests\test_buffer.py"
call :create_py_file "%ROOT%\tests\test_search.py"
call :create_py_file "%ROOT%\tests\test_syntax.py"
call :create_py_file "%ROOT%\tests\test_file_manager.py"


REM Create empty files (non - python)
call :create_file "%ROOT%\LICENSE"
call :create_file "%ROOT%\README.md"


echo Folder structure created (existing files and folders were preserved).
goto :eof

REM ----------------------------------------
REM Create empty file if does not exist
REM ----------------------------------------
:create_file
if not exist "%~1" (
    type nul > "%~1"
)

exit /b

REM ----------------------------------------
REM Create python file with GPL Header
REM ----------------------------------------
:create_py_file
if exist "%~1" exit /b

set FILEPATH=%~1
set FILENAME=%~n1

(
echo # --------------------------------------------------
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the terminal_based_code_editor Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # terminal_based_code_editor - Syntax highlighting for at least Python
echo #                   Line numbers, search and save support
echo #                   Skills: curses library, text buffers, state management
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo.
echo.
) > %FILEPATH%

exit /b