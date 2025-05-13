from grin import GrinTokenKind
from grin.inputs_outputs import *

class Central(InputOutput):
    def __init__(self, lines):
        self._lines = lines
        self._vars = {}
        self._labels = {}
        super().__init__(self)

    def get_var(self, name):
        return self._vars.get(name, 0)

    def set_var(self, name, value):
        self._vars[name] = value

    def statement_handler(self, tokens):
        start = tokens[0].kind()

        if start == GrinTokenKind.PRINT:
            self.output_print(tokens)
        elif start == GrinTokenKind.INNUM:
            self.input_num(tokens)
        elif start == GrinTokenKind.INSTR:
            self.input_string(tokens)

    def run(self):
        for line in self._lines:
            self.statement_handler(line)
