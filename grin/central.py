from grin import GrinTokenKind, GrinTokenCategory
from grin.inputs_outputs import *
from grin.arithmetic import *

class Central(InputOutput):
    def __init__(self, lines):
        self._lines = lines
        self._vars = {}
        self._labels = {}
        super().__init__(self)
        self._arith = Arithmetic(self)

    def get_var(self, name):
        return self._vars.get(name, 0)

    def set_var(self, name, value):
        self._vars[name] = value

    def let_var(self, tokens):
        initial_var = tokens[1].text()
        value = tokens[2]

        if value.kind() == GrinTokenKind.IDENTIFIER:
            final_val = self.get_var(value.text())
        else:
            final_val = value.value()
        self.set_var(initial_var, final_val)




    def statement_handler(self, tokens):
        start = tokens[0].kind()


        if start == GrinTokenKind.PRINT:
            self.output_print(tokens)
        elif start == GrinTokenKind.INNUM:
            self.input_num(tokens)
        elif start == GrinTokenKind.INSTR:
            self.input_string(tokens)
        elif start == GrinTokenKind.LET:
            self.let_var(tokens)
        elif start == GrinTokenKind.ADD:
            res = self._arith.add(tokens[1], tokens[2])
            self.set_var(tokens[1].text(), res)
        elif start == GrinTokenKind.SUB:
            res = self._arith.subtract(tokens[1], tokens[2])
            self.set_var(tokens[1].text(), res)
        elif start == GrinTokenKind.MULT:
            res = self._arith.multiply(tokens[1], tokens[2])
            self.set_var(tokens[1].text(), res)
        elif start == GrinTokenKind.DIV:
            res = self._arith.divide(tokens[1], tokens[2])
            self.set_var(tokens[1].text(), res)


    def run(self):
        for line in self._lines:
            self.statement_handler(line)

