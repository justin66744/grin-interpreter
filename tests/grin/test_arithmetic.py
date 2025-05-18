import unittest
from grin.parsing import *
from grin.central import *
import io
import contextlib

class TestArithmetic(unittest.TestCase):

    # Basic arithmetic operations
    def test_valid_add(self):
        inp = "LET A 5\nLET B 5\nADD A B\nPRINT A"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "10")

    def test_valid_sub(self):
        inp = "LET A 10\nSUB A 3\nPRINT A"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "7")

    def test_valid_mult(self):
        inp = "LET A 4\nLET B 5\nMULT A B\nPRINT A"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "20")

    def test_valid_div(self):
        inp = "LET A 10\nLET B 2\nDIV A B\nPRINT A"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "5")

    def test_string_mult(self):
        inp = 'LET S "a"\nLET N 3\nMULT S N\nPRINT S'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "aaa")

    def test_string_concat(self):
        inp = 'LET S1 "hello"\nLET S2 "world"\nADD S1 S2\nPRINT S1'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "helloworld")

    def test_add_mixed_types(self):
        inp = "LET A 5\nLET B 3.5\nADD A B\nPRINT A"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "8.5")

    def test_mult_int_float(self):
        inp = "LET A 2\nLET B 3.5\nMULT A B\nPRINT A"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "7.0")

    def test_mult_int_str(self):
        inp = 'LET A 3\nLET B "a"\nMULT A B\nPRINT A'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), 'aaa')

    def test_integer_division(self):
        inp = "LET A 10\nLET B 3\nDIV A B\nPRINT A"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "3")

    def test_float_division(self):
        inp = "LET A 10.0\nLET B 3\nDIV A B\nPRINT A"
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "3.3333333333333335")

    def test_divide_by_zero(self):
        inp = "LET A 10\nLET B 0\nDIV A B\nPRINT A"
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinDivisionByZeroError):
            interpreter = Central(run)
            interpreter.run()


    def test_invalid_add_types(self):
        inp = 'LET A 5\nLET B "text"\nADD A B\nPRINT A'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInvalidOperandsError):
            interpreter = Central(run)
            interpreter.run()

    def test_invalid_sub_types(self):
        inp = 'LET A 5\nLET B "text"\nSUB A B\nPRINT A'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInvalidOperandsError):
            interpreter = Central(run)
            interpreter.run()

    def test_invalid_mult_types(self):
        inp = 'LET A "hello"\nLET B "world"\nMULT A B\nPRINT A'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInvalidOperandsError):
            interpreter = Central(run)
            interpreter.run()

    def test_negative_str_mult_left(self):
        inp = 'LET A -3\nLET B "text"\nMULT A B\nPRINT B'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinNegativeStrMultError):
            interpreter = Central(run)
            interpreter.run()

    def test_negative_str_mult_right(self):
        inp = 'LET A "text"\nLET B -3\nMULT A B\nPRINT A'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinNegativeStrMultError):
            interpreter = Central(run)
            interpreter.run()

    def test_invalid_div_types(self):
        inp = 'LET A "text"\nLET B 2\nDIV A B\nPRINT A'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInvalidOperandsError):
            interpreter = Central(run)
            interpreter.run()



if __name__ == '__main__':
    unittest.main()