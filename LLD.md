# Low-Level Design (LLD)

## Terminal-Based Code Editor (Nano-like)

---

## 1. Overview

The Terminal-Based Code Editor is a lightweight, interactive CLI editor inspired by **nano**.
It runs inside a terminal using the **curses** library and provides essential editing features:

- Text editing with cursor navigation
- Line numbers
- File open / save
- Search functionality
- Syntax highlighting (Python at minimum)
- Status bar and command hints

The editor follows a **state-driven architecture** with separate concerns for UI rendering, input handling, buffer management, and syntax parsing.

---

## 2. Key Functional Requirements

### Core Editing

- Insert and delete characters
- Insert and delete lines
- Cursor movement (arrow keys, home/end, page up/down)

### File Operations

- Open existing file
- Save file
- Save As (new file)

### UI Features

- Line numbers (toggle optional)
- Status bar (filename, cursor position, mode)
- Help bar (key shortcuts)

### Search

- Incremental search
- Forward search
- Highlight search matches

### Syntax Highlighting

- Python syntax support:

  - Keywords
  - Strings
  - Comments
  - Numbers

---

## 3. High-Level Architecture

```
+---------------------+
| Editor Core         |
| (Main Loop)         |
+----------+----------+
           |
+----------+----------+
| State Manager       |
+----------+----------+
           |
+----------+----------+
| Input Handler       |
+----------+----------+
           |
+----------+----------+
| Text Buffer         |
+----------+----------+
           |
+----------+----------+
| Syntax Highlighter  |
+----------+----------+
           |
+----------+----------+
| Renderer (curses)   |
+---------------------+
```

---

## 4. Core Components (LLD)

---

### 4.1 Editor Core

**Responsibilities**

- Initialize curses environment
- Run main event loop
- Coordinate all subsystems
- Handle editor lifecycle (startup, shutdown)

**Key Behaviors**

- Reads user keystrokes
- Dispatches actions based on current state
- Triggers redraw after each action

---

### 4.2 State Manager

**Purpose**
Maintains global editor state.

**State Data**

- Current file path
- Cursor position (row, column)
- Scroll offset (vertical & horizontal)
- Dirty flag (unsaved changes)
- Current mode:

  - Normal
  - Insert
  - Search
  - Command

**Responsibilities**

- Track editor mode transitions
- Track selection/search state
- Provide consistent state access across modules

---

### 4.3 Text Buffer

**Purpose**
Stores and manages editable text.

**Internal Structure**

- List of strings (each string = one line)
- Cursor index references buffer positions

**Responsibilities**

- Insert/delete characters
- Insert/delete lines
- Retrieve lines for rendering
- Handle newline logic
- Maintain buffer consistency

**Edge Cases**

- Empty file
- Backspace at line start
- Insert at end of file
- Multi-line edits

---

### 4.4 Input Handler

**Purpose**
Translate raw keyboard input into editor actions.

**Responsibilities**

- Capture key presses from curses
- Map keys to editor commands:

  - Arrow keys → cursor movement
  - Ctrl+S → save
  - Ctrl+F → search
  - Ctrl+Q → quit

- Handle printable vs control characters

**Input Categories**

- Navigation keys
- Editing keys
- Command shortcuts

---

### 4.5 Renderer (Curses UI)

**Purpose**
Draw everything on the terminal screen.

**Rendered Sections**

1. **Text Area**

   - Visible portion of buffer
   - Syntax highlighted

2. **Line Numbers**

   - Left margin
   - Adjusted for scroll offset

3. **Status Bar**

   - Filename
   - Modified indicator
   - Cursor position

4. **Help Bar**

   - Key shortcuts

**Responsibilities**

- Handle screen resize
- Clear and redraw efficiently
- Apply colors and attributes

---

### 4.6 Syntax Highlighter

**Purpose**
Apply syntax coloring to text lines.

**Python Syntax Elements**

- Keywords (def, class, import, etc.)
- Strings
- Comments (#)
- Numbers

**Processing Flow**

- Parse visible lines only (performance)
- Tokenize line text
- Assign color attributes per token

**Design Considerations**

- Stateless per line
- No full AST parsing (regex/token based)
- Pluggable for other languages

---

### 4.7 Search Manager

**Purpose**
Provide text search functionality.

**Responsibilities**

- Accept search query
- Scan buffer forward
- Track match positions
- Highlight matches
- Jump cursor to next match

**Search Modes**

- Case-sensitive
- Forward only (initial design)

---

### 4.8 File Manager

**Purpose**
Handle file I/O safely.

**Responsibilities**

- Load file into text buffer
- Save buffer to file
- Handle permissions and errors
- Normalize line endings

---

## 5. Data Flow

```
User Key Press
     ↓
Input Handler
     ↓
State Manager
     ↓
Text Buffer / Search / File Ops
     ↓
Syntax Highlighter
     ↓
Renderer
     ↓
Terminal Output
```

---

## 6. State Transitions (Example)

| Current Mode | Input  | Next Mode | Action             |
| ------------ | ------ | --------- | ------------------ |
| Normal       | Ctrl+F | Search    | Open search prompt |
| Search       | Enter  | Normal    | Jump to match      |
| Normal       | Ctrl+S | Normal    | Save file          |
| Normal       | Ctrl+Q | Exit      | Quit editor        |

---

## 7. Error Handling

- File read/write failures
- Terminal resize issues
- Invalid cursor positions
- Unexpected key input

Errors are displayed in the **status bar** without crashing the editor.

---

## 8. Performance Considerations

- Render only visible lines
- Avoid full buffer redraw when possible
- Cache syntax highlight results per line
- Use lightweight data structures

---

## 9. Extensibility

- Add more language syntax definitions
- Add undo/redo stack
- Add copy/paste support
- Add configurable keybindings

---

## 10. Summary

This LLD defines a **modular, state-driven terminal editor** with:

- Clean separation of concerns
- Efficient text buffer management
- curses-based rendering
- Pluggable syntax highlighting
- Nano-like usability

It is suitable as:

- A learning project
- A systems programming showcase
- A foundation for a full-featured CLI editor
