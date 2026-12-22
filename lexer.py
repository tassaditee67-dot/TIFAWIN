
# TIFAWIN - Lexer
# Kabyle + Emoji Programming Language

import unicodedata


KEYWORDS = {
    "🚀": "START",
    "👤": "NAME_MARK",
    "🎂": "AGE_MARK",
    "📏": "HEIGHT_MARK",
    "📅": "DAYS_MARK",
    "💭": "MOOD_MARK",
    "❓": "IF",
    "🔄": "ELSE_MARK",
    "🖨️": "PRINT",
    "🎁": "GIFT",
    "🛑": "STOP"
}

EMOJIS = ["😊", "😢", "😡"]


class Token:
    def __init__(self, type, value, line, column):
        self.type = type
        self.value = value
        self.line = line
        self.column = column

    def __repr__(self):
        return f"Token({self.type}, {self.value})"


def is_letter(char):
    return unicodedata.category(char).startswith(("L", "M"))


def lexer(code):
    tokens = []
    indent_stack = [0]

    lines = code.splitlines()

    for line_number, line in enumerate(lines, 1):

        if not line.strip():
            continue

        indent = len(line) - len(line.lstrip(" "))
        content = line[indent:]

        if indent > indent_stack[-1]:
            indent_stack.append(indent)
            tokens.append(Token("INDENT", indent,
                                line_number, 1))

        elif indent < indent_stack[-1]:
            while indent < indent_stack[-1]:
                indent_stack.pop()
                tokens.append(Token("DEDENT", indent,
                                    line_number, 1))

            if indent != indent_stack[-1]:
                raise SyntaxError("Indentation incorrecte")

        i = 0

        while i < len(content):
            char = content[i]
            column = indent + i + 1

            if char.isspace():
                i += 1
                continue

            # Emoji commands
            matched = False

            for emoji, token_type in KEYWORDS.items():
                if content.startswith(emoji, i):
                    tokens.append(Token(
                        token_type, emoji,
                        line_number, column
                    ))
                    i += len(emoji)
                    matched = True
                    break

            if matched:
                continue

            # Emoji feelings
            for emoji in EMOJIS:
                if content.startswith(emoji, i):
                    tokens.append(Token(
                        "EMOJI", emoji,
                        line_number, column
                    ))
                    i += len(emoji)
                    matched = True
                    break

            if matched:
                continue

            # Strings
            if char in ('"', "'"):
                quote = char
                i += 1
                value = ""

                while i < len(content) and content[i] != quote:
                    value += content[i]
                    i += 1

                if i >= len(content):
                    raise SyntaxError(
                        f"Guillemet manquant ligne {line_number}"
                    )

                i += 1
                tokens.append(Token(
                    "STRING", value, line_number, column
                ))
                continue

            # Operators
            operators = {
                "==": "EQUAL",
                ">=": "GREATER_EQUAL",
                "<=": "LESS_EQUAL",
                ">": "GREATER",
                "<": "LESS",
                "=": "ASSIGN",
                "+": "PLUS"
            }

            operator_found = False

            for op, op_type in operators.items():
                if content.startswith(op, i):
                    tokens.append(Token(
                        op_type, op, line_number, column
                    ))
                    i += len(op)
                    operator_found = True
                    break

            if operator_found:
                continue

            # Numbers
            if char.isdigit():
                start = i

                while i < len(content) and content[i].isdigit():
                    i += 1

                if i < len(content) and content[i] == ".":
                    i += 1

                    while i < len(content) and content[i].isdigit():
                        i += 1

                value = content[start:i]

                tokens.append(Token(
                    "NUMBER", value, line_number, column
                ))
                continue

            # Kabyle identifiers
            if is_letter(char) or char == "_":
                start = i

                while i < len(content):
                    if (is_letter(content[i])
                            or content[i].isdigit()
                            or content[i] == "_"):
                        i += 1
                    else:
                        break

                value = content[start:i]

                tokens.append(Token(
                    "IDENTIFIER", value,
                    line_number, column
                ))
                continue

            raise SyntaxError(
                f"Caractère inconnu '{char}' "
                f"ligne {line_number}, colonne {column}"
            )

        tokens.append(Token("NEWLINE", "\\n",
                            line_number, len(line) + 1))

    while len(indent_stack) > 1:
        indent_stack.pop()
        tokens.append(Token("DEDENT", 0, len(lines), 1))

    tokens.append(Token("EOF", None, len(lines) + 1, 1))

    return tokens

