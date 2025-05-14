from grin import GrinTokenKind

class Arithmetic:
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

    def subtract(self, x , y):
        x = self.operand(x)
        y = self.operand(y)

        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return x - y

    def multiply(self, x, y):
        x = self.operand(x)
        y = self.operand(y)

        if isinstance(x, int) and isinstance(y, str):
            if x > 0:
                return x * y
        elif isinstance(x, str) and isinstance(y, int):
            if y > 0:
                return x * y
        elif isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return x * y

    def divide(self, x, y):
        x = self.operand(x)
        y = self.operand(y)

        if isinstance(x, int) and isinstance(y, int):
            return x // y
        elif isinstance(x, (int, float)) and isinstance(y, (int , float)):
            return x / y

