from grin import GrinTokenKind, GrinTokenCategory
from grin.inputs_outputs import *
from grin.arithmetic import *
from grin.comparisons import *
from grin.exceptions import *

class Central(InputOutput, Arithmetic, Comparisons):
    def __init__(self, lines):
        self._lines = lines
        self._vars = {}
        self._labels = {}
        self._go_sub_stack = []
        super().__init__(self)
        self._curr_line_index = 0
        ind = 0
        for i in range(len(self._lines)):
            if len(self._lines[i]) > 1 and self._lines[i][1].kind() == GrinTokenKind.COLON:
                label_name = self._lines[i][0].text()
                self._labels[label_name] = ind
                self._lines[i] = self._lines[i][2:]
            ind += 1
        self._running = True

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

        if len(tokens) > 2:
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

        try:
            if isinstance(target_val, int):
                if target_val == 0:
                    raise GrinInfiniteLoopError("GOTO 0 creates infinite loop")
                if target_val < 0:
                    raise GrinNegativeJumpError("Can't jump in a negative direction")
                return target_val

            label_name = target_val.strip('"') if isinstance(target_val, str) else target_val.text()
            if label_name not in self._labels:
                raise GrinInvalidLabelError("Label doesn't exist")
            label_line = self._labels[label_name]
            jump = label_line - self._curr_line_index
            if jump == 0:
                raise GrinInfiniteLoopError("GOTO 0 creates infinite loop")
            elif jump < 0:
                raise GrinNegativeJumpError("Can't jump in a negative direction")
            else:
                return jump
        except:
            raise GrinInvalidJumpTypeError("Invalid jump target")

    def go_sub(self, tokens):
        target = tokens[1]

        if len(tokens) > 2:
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

        try:
            if isinstance(target_val, int):
                if target_val == 0:
                    raise GrinInfiniteLoopError("GOSUB 0 creates infinite loop")
                if target_val < 0:
                    raise GrinNegativeJumpError("Can't jump in a negative direction")
                return target_val

            label_name = target_val.strip('"') if isinstance(target_val, str) else target_val.text()
            if label_name not in self._labels:
                raise GrinInvalidLabelError("Label doesn't exist")
            label_line = self._labels[label_name]
            jump = label_line - self._curr_line_index
            if jump == 0:
                raise GrinInfiniteLoopError("GOTO 0 creates infinite loop")
            elif jump < 0:
                raise GrinNegativeJumpError("Can't jump in a negative direction")
            else:
                return jump
        except:
            raise GrinInvalidJumpTypeError("Invalid jump target")

    def return_to(self, tokens):
        if not self._go_sub_stack:
            raise GrinReturnNoGosubError("RETURN without corresponding GOSUB")
        return_line = self._go_sub_stack.pop()
        jumped_to = return_line - self._curr_line_index

        return jumped_to

    def end(self):
        self._running = False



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
            return self.end()




    def run(self):
        self._curr_line_index = 0
        self._go_sub_stack = []


        while self._running and self._curr_line_index < len(self._lines):
            line = self._lines[self._curr_line_index]
            res = self.statement_handler(line)

            if isinstance(res, int):
                new_line = self._curr_line_index + res
                if new_line < 0 or new_line > len(self._lines):
                    raise GrinOutOfBoundsError("Jump would go out of bounds")
                self._curr_line_index = new_line
            else:
                self._curr_line_index += 1
