
# TIFAWIN - Parser
# Kabyle + Emoji Programming Language

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current(self):
        return self.tokens[self.position]

    def check(self, token_type):
        return self.current().type == token_type

    def advance(self):
        token = self.current()
        if not self.check("EOF"):
            self.position += 1
        return token

    def match(self, token_type):
        if self.check(token_type):
            return self.advance()
        return None

    def expect(self, token_type):
        if self.check(token_type):
            return self.advance()

        token = self.current()
        raise SyntaxError(
            f"Erreur syntaxique ligne {token.line}: "
            f"{token_type} attendu, {token.type} trouve"
        )

    def skip_newlines(self):
        while self.match("NEWLINE"):
            pass

    # Programme principal
    def parse(self):
        self.expect("START")
        self.skip_newlines()

        statements = []

        while not self.check("STOP") and not self.check("EOF"):
            statements.append(self.parse_statement())
            self.skip_newlines()

        self.expect("STOP")
        self.skip_newlines()
        self.expect("EOF")

        return {
            "type": "Program",
            "statements": statements
        }

    # Instructions
    def parse_statement(self):

        if self.check("NAME_MARK"):
            return self.parse_declaration()

        if self.check("AGE_MARK"):
            return self.parse_declaration()

        if self.check("HEIGHT_MARK"):
            return self.parse_declaration()

        if self.check("DAYS_MARK"):
            return self.parse_declaration()

        if self.check("MOOD_MARK"):
            return self.parse_declaration()

        if self.check("PRINT"):
            return self.parse_print()

        if self.check("IF"):
            return self.parse_if()

        if self.check("GIFT"):
            return self.parse_gift()

        token = self.current()
        raise SyntaxError(
            f"Instruction inconnue ligne {token.line}: {token.value}"
        )

    # Declaration des variables
    def parse_declaration(self):
        marker = self.advance()
        name = self.expect("IDENTIFIER")
        self.expect("ASSIGN")
        value = self.parse_expression()
        self.expect("NEWLINE")

        return {
            "type": "Declaration",
            "marker": marker.value,
            "name": name.value,
            "value": value
        }

    # Affichage
    def parse_print(self):
        self.expect("PRINT")
        expression = self.parse_expression()
        self.expect("NEWLINE")

        return {
            "type": "Print",
            "expression": expression
        }

    # Conditions
    def parse_if(self):
        self.expect("IF")

        condition = self.parse_expression()
        self.expect("NEWLINE")

        body = self.parse_block()

        branches = [{
            "condition": condition,
            "body": body
        }]

        else_body = None

        while self.match("ELSE_MARK"):

            if not self.check("NEWLINE"):
                condition = self.parse_expression()
                self.expect("NEWLINE")

                body = self.parse_block()

                branches.append({
                    "condition": condition,
                    "body": body
                })

            else:
                self.expect("NEWLINE")
                else_body = self.parse_block()
                break

        return {
            "type": "If",
            "branches": branches,
            "else_body": else_body
        }

    # Bloc d'instructions
    def parse_block(self):
        self.expect("INDENT")
        statements = []
        self.skip_newlines()

        while not self.check("DEDENT") and not self.check("EOF"):
            statements.append(self.parse_statement())
            self.skip_newlines()

        self.expect("DEDENT")

        return statements

    # Cadeau
    def parse_gift(self):
        self.expect("GIFT")
        self.expect("NEWLINE")

        body = self.parse_block()

        return {
            "type": "Gift",
            "count": {
                "type": "Number",
                "value": 1
            },
            "body": body
        }

    # Expressions
    def parse_expression(self):
        left = self.parse_primary()

        # Addition
        while self.match("PLUS"):
            right = self.parse_primary()

            left = {
                "type": "Binary",
                "operator": "+",
                "left": left,
                "right": right
            }

        # Comparaison
        if (
            self.check("EQUAL")
            or self.check("GREATER_EQUAL")
            or self.check("LESS_EQUAL")
            or self.check("GREATER")
            or self.check("LESS")
        ):
            operator = self.advance()
            right = self.parse_primary()

            left = {
                "type": "Binary",
                "operator": operator.value,
                "left": left,
                "right": right
            }

        return left

    # Valeurs simples
    def parse_primary(self):
        token = self.current()

        if self.match("STRING"):
            return {
                "type": "String",
                "value": token.value
            }

        if self.match("NUMBER"):
            value = (
                float(token.value)
                if "." in token.value
                else int(token.value)
            )
            return {
                "type": "Number",
                "value": value
            }

        if self.match("EMOJI"):
            return {
                "type": "Emoji",
                "value": token.value
            }

        if self.match("IDENTIFIER"):
            return {
                "type": "Variable",
                "name": token.value
            }

        raise SyntaxError(
            f"Expression invalide ligne {token.line}: {token.value}"
        )


def parse(tokens):
    parser = Parser(tokens)
    return parser.parse()
