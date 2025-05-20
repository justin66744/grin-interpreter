from grin import GrinTokenKind
from grin.exceptions import *

class Arithmetic:
    # Can't cover because it's not the first inherited class
    def __init__(self, central_state):
        self._state = central_state

    def operand(self, token):
        if token.kind() == GrinTokenKind.IDENTIFIER:
            return self._state.get_var(token.text())
        return token.value()

    def add(self, x, y):
        x = self.operand(x)
        y = self.operand(y)

        if isinstance(x, str) and isinstance(y, str):
            return x + y
        elif isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return x + y
        else:
            raise GrinInvalidOperandsError("Invalid operands; can't add")

    def subtract(self, x , y):
        x = self.operand(x)
        y = self.operand(y)

        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return x - y
        else:
            raise GrinInvalidOperandsError("Invalid operands; can't subtract")

    def multiply(self, x, y):
        x = self.operand(x)
        y = self.operand(y)

        if isinstance(x, int) and isinstance(y, str):
            if x > 0:
                return x * y
            else:
                raise GrinNegativeStrMultError("Can't multiply a string negatively")
        elif isinstance(x, str) and isinstance(y, int):
            if y > 0:
                return x * y
            else:
                raise GrinNegativeStrMultError("Can't multiply a string negatively")
        elif isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return x * y
        else:
            raise GrinInvalidOperandsError("Invalid operands; can't multiply")

    def divide(self, x, y):
        x = self.operand(x)
        y = self.operand(y)

        if y == 0:
            raise GrinDivisionByZeroError("Division by zero is not allowed")

        if isinstance(x, int) and isinstance(y, int):
            return x // y
        elif isinstance(x, (int, float)) and isinstance(y, (int , float)):
            return x / y
        else:
            raise GrinInvalidOperandsError("Invalid operands; can't divide")

