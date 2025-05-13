class InputOutput:
    def __init__(self, central_state):
        self._state = central_state

    def output_print(self, tokens):
        var_name = tokens[1].text()
        value = self._state.get_var(tokens[1].text())

        value = int(value) if isinstance(value, float) and value.is_integer() else value
        print(value)

    def input_num(self, tokens):
        var_name = tokens[1].text()
        user_inp = input().strip()

        try:
            val = float(user_inp) if '.' in user_inp else int(user_inp)
            self._state.set_var(var_name, val)
        except ValueError:
            return "Invalid number"

    def input_string(self, tokens):
        var_name = tokens[1].text()
        value = input().strip()
        self._state.set_var(var_name, value)