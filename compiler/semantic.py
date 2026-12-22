

# TIFAWIN - Semantic Analyzer
# Kabyle + Emoji Programming Language


class SemanticError(Exception):
    pass


class SemanticAnalyzer:

    def __init__(self):
        self.symbols = {}

        # Types des variables TIFAWIN
        self.expected_variables = {
            "👤": ("isem", "STRING"),
            "🎂": ("leɛmer", "NUMBER"),
            "📏": ("teɣzi", "NUMBER"),
            "📅": ("ussan", "NUMBER"),
            "💭": ("lḥal", "EMOJI")
        }

    # Verification du type d'une expression
    def check_expression(self, expression):

        expr_type = expression["type"]

        if expr_type == "String":
            return "STRING"

        if expr_type == "Number":
            return "NUMBER"

        if expr_type == "Emoji":
            return "EMOJI"

        if expr_type == "Variable":
            name = expression["name"]

            if name not in self.symbols:
                raise SemanticError(
                    f"Variable '{name}' non declaree"
                )

            return self.symbols[name]

        if expr_type == "Binary":

            left_type = self.check_expression(
                expression["left"]
            )

            right_type = self.check_expression(
                expression["right"]
            )

            operator = expression["operator"]

            if operator == "+":

                if left_type == "NUMBER" and right_type == "NUMBER":
                    return "NUMBER"

                return "STRING"

            if operator in ["==", ">", "<", ">=", "<="]:

                if operator != "==":

                    if left_type != "NUMBER" or right_type != "NUMBER":
                        raise SemanticError(
                            "Comparaison numerique invalide"
                        )

                elif left_type != right_type:

                    raise SemanticError(
                        "Types incompatibles dans la comparaison"
                    )

                return "BOOLEAN"

        raise SemanticError("Expression inconnue")

    # Analyse des declarations
    def check_declaration(self, statement):

        marker = statement["marker"]
        name = statement["name"]
        value = statement["value"]

        if marker not in self.expected_variables:
            raise SemanticError("Marqueur inconnu")

        expected_name, expected_type = (
            self.expected_variables[marker]
        )

        if name != expected_name:
            raise SemanticError(
                f"Le marqueur {marker} doit utiliser "
                f"la variable '{expected_name}'"
            )

        if name in self.symbols:
            raise SemanticError(
                f"Variable '{name}' deja declaree"
            )

        actual_type = self.check_expression(value)

        if actual_type != expected_type:
            raise SemanticError(
                f"Type incorrect pour '{name}': "
                f"{expected_type} attendu, {actual_type} trouve"
            )

        self.symbols[name] = expected_type

        print(f"[OK] Variable '{name}' declaree")

    # Analyse des instructions
    def check_statement(self, statement):

        statement_type = statement["type"]

        if statement_type == "Declaration":

            self.check_declaration(statement)

        elif statement_type == "Print":

            self.check_expression(
                statement["expression"]
            )

            print("[OK] Instruction PRINT validee")

        elif statement_type == "If":

            for branch in statement["branches"]:

                condition_type = self.check_expression(
                    branch["condition"]
                )

                if condition_type != "BOOLEAN":
                    raise SemanticError(
                        "La condition doit etre booleenne"
                    )

                self.check_block(branch["body"])

            if statement["else_body"] is not None:
                self.check_block(statement["else_body"])

        elif statement_type == "Gift":

            count_type = self.check_expression(
                statement["count"]
            )

            if count_type != "NUMBER":
                raise SemanticError(
                    "Le nombre de repetitions doit etre numerique"
                )

            count_expression = statement["count"]

            if count_expression["type"] == "Number":

                count = count_expression["value"]

                if isinstance(count, float):
                    raise SemanticError(
                        "Le nombre de repetitions doit etre un entier"
                    )

                if count < 0:
                    raise SemanticError(
                        "Le nombre de repetitions ne peut pas etre negatif"
                    )

            self.check_block(statement["body"])

        else:

            raise SemanticError(
                f"Instruction inconnue: {statement_type}"
            )

    # Analyse d'un bloc
    def check_block(self, statements):

        for statement in statements:
            self.check_statement(statement)

    # Analyse du programme complet
    def analyze(self, tree):

        if tree["type"] != "Program":
            raise SemanticError("Programme invalide")

        self.check_block(tree["statements"])

        print("\nAnalyse semantique terminee avec succes!")
        print("Variables declarees:", self.symbols)

        return self.symbols


def analyze(tree):

    analyzer = SemanticAnalyzer()

    return analyzer.analyze(tree)
