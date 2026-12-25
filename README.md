# Text2Hex

A lightweight command-line tool for converting text to hexadecimal and hexadecimal back to text.

## Features

- Convert text to hexadecimal.
- Convert hexadecimal to text.
- Simple and lightweight CLI.
- Interactive terminal UI (TUI) for converting in both directions.
- Easy to install and use.

## Installation

Clone the repository:

```bash
git clone https://github.com/SMHO179/Text2Hex.git
cd Text2Hex
```

Install in editable mode:

```bash
pip install -e .
```

## Usage

Run the tool:

```bash
text2hex
```

Enter your text and get its hexadecimal representation.

### Terminal UI (TUI)

Install with the TUI extra:

```bash
pip install -e ".[tui]"
text2hex-tui
```

In the TUI, choose a mode (Text -> Hex or Hex -> Text), type your input, and press **Convert** or `Ctrl+Enter`. You can also swap input/output (`Ctrl+R`), copy the result (`Ctrl+Y`), clear (`Ctrl+L`), and quit (`Ctrl+Q`).

## Requirements

- Python 3.10+

## License

MIT License
