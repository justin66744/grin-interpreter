import unittest
from grin.parsing import *
from grin.central import *
import io
import contextlib
import sys


class TestCentral(unittest.TestCase):

    def test_var_assignment(self):
        inp = "LET X 5\nPRINT X\n."
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "5")

    def test_arithmetic_operations(self):
        inp = 'LET A 10\nLET B 5\nADD A B\nSUB A 3\nMULT A 2\nDIV A 4\nPRINT A\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "6")

    def test_goto_statement(self):
        inp = 'LET X 1\nGOTO 2\nLET X 2\nPRINT X\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "1")

    def test_conditional_goto(self):
        inp = 'LET X 5\nGOTO 2 IF X > 3\nPRINT "NO"\nPRINT "YES"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "YES")

    def test_gosub_return(self):
        inp = 'LET X 1\nGOSUB 3\nPRINT X\nEND\nLET X 2\nRETURN\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "2")

    def test_input_num(self):
        inp = "INNUM X\nPRINT X"
        run = list(parse(inp.split('\n')))

        old_stdin = sys.stdin
        sys.stdin = io.StringIO("42\n")

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        sys.stdin = old_stdin

        self.assertEqual(output.getvalue().strip(), "42")

    def test_input_str(self):
        inp = 'INSTR NAME\nPRINT NAME\n.'
        run = list(parse(inp.split('\n')))

        old_stdin = sys.stdin
        sys.stdin = io.StringIO("Gerald\n")

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        sys.stdin = old_stdin

        self.assertEqual(output.getvalue().strip(), "Gerald")

    def test_error_handling(self):
        inp = 'LET X 10\nLET Y 0\nDIV X Y\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinDivisionByZeroError):
            interpreter = Central(run)
            interpreter.run()

    def test_label_jumping(self):
        inp = 'LET X 1\nGOTO "SKIP"\nLET X 2\nSKIP: PRINT X\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "1")

    def test_string_operations(self):
        inp = 'LET S1 "Hello"\nLET S2 "World"\nADD S1 S2\nPRINT S1\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "HelloWorld")


if __name__ == '__main__':
    unittest.main()