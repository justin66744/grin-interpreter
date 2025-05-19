import unittest
from grin import *
import contextlib
import io
import sys

class TestIOs(unittest.TestCase):

    def test_print_integer(self):
        inp = "LET X 42\nPRINT X"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "42")


    def test_print_float(self):
        inp = "LET Y 3.14\nPRINT Y"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "3.14")

    def test_print_string(self):
        inp = 'PRINT "Hello"'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "Hello")

    def test_print_empty_string(self):
        inp = 'LET EMPTY ""\nPRINT EMPTY'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "")

    def test_input_num_integer(self):
        inp = "LET NUM 42\nPRINT NUM"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "42")

    def test_input_num_float(self):
        inp = "LET NUM 3.14\nPRINT NUM"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "3.14")


    def test_input_str_normal(self):
        inp = 'LET TEXT "Hello World"\nPRINT TEXT'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "Hello World")


    def test_input_str_whitespace(self):
        inp = 'LET TEXT "   spaces   "\nPRINT TEXT'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "spaces")

    def test_input_num_int(self):
        inp = "INNUM X\nPRINT X\n."
        run = list(parse(inp.split('\n')))

        test_input = io.StringIO("30\n")
        sys.stdin = test_input

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "30")

    def test_input_str(self):
        inp = "INSTR X\nPRINT X\n."
        run = list(parse(inp.split('\n')))

        test_input = io.StringIO("Hello\n")
        sys.stdin = test_input

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "Hello")

    def test_input_num_error(self):
        inp = "INNUM X\nPRINT X\n."
        run = list(parse(inp.split('\n')))

        test_input = io.StringIO("String\n")
        sys.stdin = test_input

        with self.assertRaises(GrinINNUMError):
            interpreter = Central(run)
            interpreter.run()

if __name__ == '__main__':
    unittest.main()
