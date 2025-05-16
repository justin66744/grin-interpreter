from grin import GrinTokenKind, GrinTokenCategory
from grin.inputs_outputs import *
from grin.arithmetic import *
from grin.comparisons import *

class Central(InputOutput, Arithmetic, Comparisons):
    def __init__(self, lines):
        self._lines = lines
        self._vars = {}
        self._labels = {}
        self._go_sub_stack = []
        super().__init__(self)
        self._curr_line_index = 0
        i = 0
        for line in self._lines:
            if len(line) > 1 and line[0].kind() == GrinTokenKind.IDENTIFIER and line[1].kind() == GrinTokenKind.COLON:
                label_name = line[0].text()
                self._labels[label_name] = i
            i += 1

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

    def label(self, tokens):
        label_name = tokens[1].text()
        self._labels[label_name] = self._curr_line_index

    def goto(self, tokens):
        target = tokens[1]

        if tokens[2].kind() == GrinTokenKind.IF:
            x = tokens[3]
            y = tokens[5]
            op = tokens[4]
            if self.eval_comp(x, y, op) is False:
                return 1

        if target.kind() == GrinTokenKind.IDENTIFIER:
            target_val = self.get_var(target.text())
        else:
            target_val = target.value()

        if isinstance(target_val, int):
            return target_val
        else:
            label_name = target_val.strip('"') if isinstance(target_val, str) else target_val.text()
            label_line = self._labels[label_name]
            return label_line - self._curr_line_index

    def go_sub(self, tokens):
        target = tokens[1]

        if tokens[2].kind() == GrinTokenKind.IF:
            x = tokens[3]
            y = tokens[5]
            op = tokens[4]
            if self.eval_comp(x, y, op) is False:
                return 1

        self._go_sub_stack.append(self._curr_line_index + 1)

        if target.kind() == GrinTokenKind.IDENTIFIER:
            target_val = self.get_var(target.text())
        else:
            target_val = target.value()

        if isinstance(target_val, int):
            return target_val
        else:
            label_name = target_val.strip('"') if isinstance(target_val, str) else target_val.text()
            label_line = self._labels[label_name]
            return label_line - self._curr_line_index

    def return_to(self, tokens):
        return_line = self._go_sub_stack.pop()
        jumped_to = return_line - self._curr_line_index

        return jumped_to

    def end(self, tokens):
        return len(self._lines)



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
            res = self.add(tokens[1], tokens[2])
            self.set_var(tokens[1].text(), res)
        elif start == GrinTokenKind.SUB:
            res = self.subtract(tokens[1], tokens[2])
            self.set_var(tokens[1].text(), res)
        elif start == GrinTokenKind.MULT:
            res = self.multiply(tokens[1], tokens[2])
            self.set_var(tokens[1].text(), res)
        elif start == GrinTokenKind.DIV:
            res = self.divide(tokens[1], tokens[2])
            self.set_var(tokens[1].text(), res)
        elif start == GrinTokenKind.GOTO:
            return self.goto(tokens)
        elif start == GrinTokenKind.GOSUB:
            return self.go_sub(tokens)
        elif start == GrinTokenKind.RETURN:
            return self.return_to(tokens)
        elif start == GrinTokenKind.END:
            return self.end(tokens)




    def run(self):
        self._curr_line_index = 0
        self._go_sub_stack = []

        while self._curr_line_index < len(self._lines):
            line = self._lines[self._curr_line_index]
            res = self.statement_handler(line)

            if isinstance(res, int):
                self._curr_line_index += res
            else:
                self._curr_line_index += 1

            if self._curr_line_index < 0:
                self._curr_line_index = 0
            elif self._curr_line_index >= len(self._lines):
                break
