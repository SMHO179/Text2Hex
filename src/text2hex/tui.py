from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Container, Horizontal
from textual.widgets import Button, Footer, Header, RadioButton, RadioSet, Static, TextArea

from text2hex.converter import convert_hex, convert_text


class Text2HexApp(App):
    """A terminal UI for converting between text and hexadecimal."""

    TITLE = "Text2Hex"
    SUB_TITLE = "Text <-> Hex converter"

    CSS = """
    #body {
        padding: 0 1;
    }

    #mode {
        layout: horizontal;
        height: auto;
        border: round $primary;
        padding: 0 1;
    }

    #mode RadioButton {
        width: auto;
        margin: 0 2 0 0;
    }

    #input, #output {
        height: 5;
        border: round $primary;
    }

    #input:focus, #output:focus {
        border: round $accent;
    }

    #status {
        height: 1;
        color: $text-muted;
    }

    #status.error {
        color: $error;
        text-style: bold;
    }

    #status.success {
        color: $success;
    }

    #buttons {
        height: auto;
    }

    #buttons Button {
        margin: 0 1 0 0;
        min-width: 12;
    }
    """

    BINDINGS = [
        Binding("ctrl+enter", "convert", "Convert", priority=True),
        Binding("ctrl+y", "copy_output", "Copy"),
        Binding("ctrl+r", "swap", "Swap", priority=True),
        Binding("ctrl+l", "clear", "Clear"),
        Binding("ctrl+q", "quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        yield Header()
        with Container(id="body"):
            with RadioSet(id="mode"):
                yield RadioButton("Text -> Hex", value=True, id="text-to-hex")
                yield RadioButton("Hex -> Text", id="hex-to-text")

            yield TextArea(id="input", placeholder="Type text to convert...")
            yield TextArea(id="output", read_only=True)

            yield Static("", id="status")

            with Horizontal(id="buttons"):
                yield Button("Convert", variant="primary", id="convert")
                yield Button("Swap", id="swap")
                yield Button("Copy", id="copy")
                yield Button("Clear", id="clear")
        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#mode", RadioSet).border_title = "Mode"
        self.query_one("#input", TextArea).border_title = "Input"
        self.query_one("#output", TextArea).border_title = "Output"
        self.query_one("#input", TextArea).focus()

    def _is_text_to_hex(self) -> bool:
        return self.query_one("#mode", RadioSet).pressed_index == 0

    def _input(self) -> TextArea:
        return self.query_one("#input", TextArea)

    def _output(self) -> TextArea:
        return self.query_one("#output", TextArea)

    def _set_status(self, message: str, kind: str = "") -> None:
        status = self.query_one("#status", Static)
        status.update(message)
        status.set_classes(kind)

    def _refresh_placeholders(self) -> None:
        if self._is_text_to_hex():
            self._input().placeholder = "Type text to convert..."
        else:
            self._input().placeholder = "Type hex to convert (e.g. 68656c6c6f)..."

    def on_radio_set_changed(self, event: RadioSet.Changed) -> None:
        self._refresh_placeholders()
        self._set_status("")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        actions = {
            "convert": self.action_convert,
            "swap": self.action_swap,
            "copy": self.action_copy_output,
            "clear": self.action_clear,
        }
        action = actions.get(event.button.id or "")
        if action is not None:
            action()

    def action_convert(self) -> None:
        source = self._input().text
        output = self._output()

        if not source:
            output.load_text("")
            self._set_status("Enter some input first.", "error")
            return

        if self._is_text_to_hex():
            output.load_text(convert_hex(source))
        else:
            try:
                output.load_text(convert_text(source.strip()))
            except (ValueError, UnicodeDecodeError):
                output.load_text("")
                self._set_status("Error: Invalid hexadecimal input.", "error")
                return

        self._set_status("Converted.", "success")

    def action_swap(self) -> None:
        result = self._output().text
        if not result:
            self._set_status("Nothing to swap - convert something first.", "error")
            return

        mode = self.query_one("#mode", RadioSet)
        buttons = list(mode.query(RadioButton))
        target = buttons[1] if self._is_text_to_hex() else buttons[0]
        target.value = True

        self._input().load_text(result)
        self._output().load_text("")
        self._set_status("Swapped input and output.", "success")
        self._refresh_placeholders()

    def action_copy_output(self) -> None:
        result = self._output().text
        if not result:
            self._set_status("Nothing to copy.", "error")
            return
        self.copy_to_clipboard(result)
        self._set_status("Copied to clipboard.", "success")

    def action_clear(self) -> None:
        self._input().load_text("")
        self._output().load_text("")
        self._set_status("")
        self._input().focus()


def run() -> None:
    Text2HexApp().run()
