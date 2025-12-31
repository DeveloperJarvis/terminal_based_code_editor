# terminal_based_code_editor

A lightweight **terminal-based code editor (nano-like)** written in **Python**, built using the **curses** library.
It supports **syntax highlighting (Python)**, **line numbers**, **search**, and **file save functionality**, with a clean internal architecture based on **text buffers** and **state management**.

---

## Table of Contents

* [Overview](#overview)
* [Key Features](#key-features)
* [Design Goals](#design-goals)
* [Architecture Overview](#architecture-overview)
* [Requirements](#requirements)
* [Usage](#usage)
* [Key Bindings](#key-bindings)
* [Limitations](#limitations)
* [Feature Roadmap](#feature-roadmap)
* [License](#license)
* [Author](#author)

---

## Overview

**terminal_based_code_editor** is a learning-focused yet extensible terminal editor inspired by **nano**.
It demonstrates how to build an interactive text editor using:

* Terminal UI rendering via `curses`
* Efficient text buffer manipulation
* Explicit editor state management
* Token-based syntax highlighting

The project is designed to be readable, modular, and extensible rather than a full nano replacement.

---

## Key Features

### Editing

* Insert and delete text
* Multi-line text buffer
* Cursor navigation (arrow keys)
* Line-based editing

### UI

* Line numbers
* Status bar (file name, cursor position, modified state)
* Help bar with key shortcuts
* Responsive to terminal resizing

### File Operations

* Open existing files
* Save file
* Save As support
* Modified-file tracking

### Search

* Forward search
* Cursor jump to match
* Search highlighting

### Syntax Highlighting

* Python syntax support:

  * Keywords
  * Strings
  * Comments
  * Numbers
* Highlighting applied only to visible lines for performance

---

## Design Goals

* **Simplicity**: Minimal but usable editor
* **Modularity**: Clear separation of concerns
* **Educational value**: Easy to understand internal logic
* **Extensibility**: Easy to add features or languages

---

## Architecture Overview

The editor follows a layered, state-driven design:

```
Editor Core
 ├── Input Handler
 ├── State Manager
 ├── Text Buffer
 ├── Syntax Highlighter
 ├── Renderer (curses)
 ├── Search Manager
 └── File Manager
```

Each component has a single responsibility and communicates through shared editor state.

---

## Requirements

* Python 3.x
* Unix-like terminal (Linux / macOS preferred)
* Windows (via Windows Terminal or WSL)
* Standard Python `curses` module

> ⚠ On Windows, `curses` may require `windows-curses`

---

## Usage

1. Run the editor from the terminal:

   ```
   python terminal_based_code_editor.py <optional_filename>
   ```

2. If a filename is provided, it opens the file.

3. If no filename is provided, it starts with an empty buffer.

---

## Key Bindings

| Shortcut   | Action           |
| ---------- | ---------------- |
| Ctrl+S     | Save file        |
| Ctrl+Q     | Quit editor      |
| Ctrl+F     | Search           |
| Arrow Keys | Move cursor      |
| Enter      | New line         |
| Backspace  | Delete character |

*(Key bindings may evolve as features expand.)*

---

## Limitations

* No undo/redo (yet)
* No mouse support
* No copy/paste integration
* Limited to basic Python syntax highlighting
* Single-file editing only

These are intentional trade-offs for simplicity.

---

## Feature Roadmap

### Phase 1 – Core (Completed / In Progress)

* Basic text editing
* Line numbers
* File open/save
* Status and help bars
* Python syntax highlighting
* Search support

---

### Phase 2 – Usability Enhancements

* Undo / redo stack
* Word-wise cursor movement
* Page up / page down
* Improved search (next / previous match)
* Configurable tab width

---

### Phase 3 – Advanced Editing

* Multiple file buffers
* Copy / cut / paste
* Selection highlighting
* Auto-indentation for Python
* Bracket matching

---

### Phase 4 – Extensibility

* Pluggable syntax highlighting
* Support for additional languages
* User configuration file
* Custom key bindings

---

### Phase 5 – Stability & Polish

* Improved error handling
* Performance optimizations
* Unit tests for buffer and state logic
* Documentation and examples

---

## License

This project is licensed under the **GNU General Public License v3.0 or later**.

See the `LICENSE` file for full details.

---

## Author

**Developer Jarvis (Pen Name)**
GitHub: [https://github.com/DeveloperJarvis](https://github.com/DeveloperJarvis)

