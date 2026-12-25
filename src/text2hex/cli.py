from text2hex.converter import convert_hex, convert_text


def main():
    print("=== Text2Hex ===")
    print("[1] Text to Hex")
    print("[2] Hex to Text")
    print("[0] Exit")

    choice = input("\nChoose an option: ").strip()

    if choice == "1":
        text = input("Enter your text: ")
        print("Hex:", convert_hex(text))

    elif choice == "2":
        hex_input = input("Enter your hex: ")
        try:
            print("Text:", convert_text(hex_input))
        except (ValueError, UnicodeDecodeError):
            print("Error: Invalid hexadecimal input.")

    elif choice == "0":
        print("Goodbye!")

    else:
        print("Invalid option!")


def tui_main():
    try:
        from text2hex.tui import run
    except ImportError:
        print("The TUI requires the 'textual' package.")
        print("Install it with: pip install 'text2hex[tui]'")
        raise SystemExit(1)
    run()


if __name__ == "__main__":
    main()
