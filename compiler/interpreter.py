
# TIFAWIN - Interpreter
# Kabyle + Emoji Programming Language


class Interpreter:

    def __init__(self):
        self.variables = {}

    # Evaluation des expressions
    def evaluate(self, expression):

        expr_type = expression["type"]

        if expr_type == "String":
            return expression["value"]

        if expr_type == "Number":
            return expression["value"]

        if expr_type == "Emoji":
            return expression["value"]

        if expr_type == "Variable":

            name = expression["name"]

            if name not in self.variables:
                raise NameError(
                    f"Variable '{name}' non declaree"
                )

            return self.variables[name]

        if expr_type == "Binary":

            left = self.evaluate(expression["left"])
            right = self.evaluate(expression["right"])

            operator = expression["operator"]

            if operator == "+":

                if isinstance(left, (int, float)) and isinstance(
                    right, (int, float)
                ):
                    return left + right

                return str(left) + str(right)

            if operator == "==":
                return left == right

            if operator == ">":
                return left > right

            if operator == "<":
                return left < right

            if operator == ">=":
                return left >= right

            if operator == "<=":
                return left <= right

        raise ValueError("Expression inconnue")

    # Execution des instructions
    def execute_statement(self, statement):

        statement_type = statement["type"]

        # Declaration
        if statement_type == "Declaration":

            name = statement["name"]
            value = self.evaluate(statement["value"])

            self.variables[name] = value

        # Affichage
        elif statement_type == "Print":

            result = self.evaluate(
                statement["expression"]
            )

            print(result)

        # Conditions
        elif statement_type == "If":

            executed = False

            for branch in statement["branches"]:

                condition = self.evaluate(
                    branch["condition"]
                )

                if condition:
                    self.execute_block(branch["body"])
                    executed = True
                    break

            if not executed and statement["else_body"] is not None:
                self.execute_block(statement["else_body"])

        # Repetition
        elif statement_type == "Gift":

            count = self.evaluate(statement["count"])

            if isinstance(count, bool) or not isinstance(count, int):
                raise ValueError(
                    "Le nombre de repetitions doit etre un entier"
                )

            if count < 0:
                raise ValueError(
                    "Le nombre de repetitions ne peut pas etre negatif"
                )

            if count > 10000:
                raise ValueError(
                    "Nombre de repetitions trop grand"
                )

            for i in range(count):
                self.execute_block(statement["body"])

        else:

            raise ValueError(
                f"Instruction inconnue: {statement_type}"
            )

    # Execution d'un bloc
    def execute_block(self, statements):

        for statement in statements:
            self.execute_statement(statement)

    # Execution du programme complet
    def run(self, tree):

        if tree["type"] != "Program":
            raise ValueError("Programme TIFAWIN invalide")

        print("===== TIFAWIN =====")

        self.execute_block(tree["statements"])

        print("===================")
        print("Programme execute avec succes!")

        return self.variables


def interpret(tree):

    interpreter = Interpreter()

    return interpreter.run(tree)
