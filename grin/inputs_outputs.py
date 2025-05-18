from grin import GrinTokenKind
from grin.exceptions import *

class InputOutput:
    def __init__(self, central_state):
        self._state = central_state

    def output_print(self, tokens):
        var_name = tokens[1]
        if var_name.kind() == GrinTokenKind.IDENTIFIER:
            val = self._state.get_var(var_name.text())
        else:
            val = var_name.value()
        print(val)

    def input_num(self, tokens):
        var_name = tokens[1].text()
        user_inp = input().strip()
        try:
            val = float(user_inp) if '.' in user_inp else int(user_inp)
        except ValueError:
            raise GrinINNUMError("Must be integer or float")
        self._state.set_var(var_name, val)


    def input_string(self, tokens):
        var_name = tokens[1].text()
        value = input().strip()
        self._state.set_var(var_name, value)