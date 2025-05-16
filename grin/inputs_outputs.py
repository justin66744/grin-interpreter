from grin import GrinTokenKind
from grin.exceptions import *

class InputOutput:
    def __init__(self, central_state):
        self._state = central_state

    def output_print(self, tokens):

        if len(tokens) < 2:
            raise GrinInvalidStatementError("PRINT statement needs more arguments")

        var_name = tokens[1]
        try:
            if var_name.kind() == GrinTokenKind.IDENTIFIER:
                val = self._state.get_var(var_name.text())
            else:
                val = var_name.value()
            print(val)
        except:
            raise GrinInvalidStatementError("Invalid statement argument")

    def input_num(self, tokens):
        if len(tokens) < 2:
            raise GrinInvalidStatementError("INNUM missing variable")

        var_name = tokens[1].text()
        user_inp = input().strip()

        if not user_inp:
            raise GrinEmptyINNUMError("INNUM got empty input")

        try:
            val = float(user_inp) if '.' in user_inp else int(user_inp)
            self._state.set_var(var_name, val)
        except ValueError:
            raise GrinInvalidINNUMError("Invalid number for INNUM")

    def input_string(self, tokens):
        if len(tokens) < 2:
            raise GrinInvalidStatementError("INSTR missing variable")

        var_name = tokens[1].text()
        value = input().strip()
        self._state.set_var(var_name, value)