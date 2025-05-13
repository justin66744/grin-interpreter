from inputs_outputs import *

class Central:
    def __init__(self, lines):
        self._lines = lines
        self._vars = {}
        self._labels = {}
        self._io = InputOutput(self)

    def get_var(self, name):
        return self._vars.get(name, 0)

    def set_var(self, name, value):
        self._vars[name] = value

    def statement_handler(self, tokens):
        start = tokens[0].text()

        if start == 'PRINT':
            self._io.output_print(tokens)
        elif start == 'INNUM':
            self._io.input_num(tokens)
        elif start == 'INSTR':
            self._io.input_string(tokens)
