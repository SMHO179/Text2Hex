def convert_hex(text):
    return text.encode("utf-8").hex()


def convert_text(hex_input):
    return bytes.fromhex(hex_input).decode("utf-8")
