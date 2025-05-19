import unittest
from grin.parsing import *
from grin.central import *
import io
import contextlib

class TestComparisons(unittest.TestCase):
    def test_equal_int(self):
        inp = 'LET A 5\nLET B 5\nGOTO 2 IF A = B\nEND\nPRINT "equal"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "equal")

    def test_not_equal_int(self):
        inp = 'LET A 5\nLET B 6\nGOTO 2 IF A <> B\nEND\nPRINT "not equal"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "not equal")

    def test_less_than_int(self):
        inp = 'LET A 4\nLET B 5\nGOTO 2 IF A < B\nEND\nPRINT "less"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "less")

    def test_greater_than_int(self):
        inp = 'LET A 6\nLET B 5\nGOTO 2 IF A > B\nEND\nPRINT "greater"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "greater")

    def test_less_or_equal_int(self):
        inp = 'LET A 5\nLET B 6\nGOTO 2 IF A <= B\nEND\nPRINT "less or equal"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "less or equal")

    def test_greater_or_equal_int(self):
        inp = 'LET A 5\nLET B 5\nGOTO 2 IF A >= B\nEND\nPRINT "greater or equal"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "greater or equal")

    def test_equal_float(self):
        inp = 'LET A 5.0\nGOTO 2 IF A = 5.0\nEND\nPRINT "equal float"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "equal float")

    def test_not_equal_float(self):
        inp = 'LET A 5.1\nLET B 5.0\nGOTO 2 IF A <> B\nEND\nPRINT "not equal float"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "not equal float")

    def test_equal_string(self):
        inp = 'LET A "hello"\nLET B "hello"\nGOTO 2 IF A = B\nEND\nPRINT "equal string"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "equal string")

    def test_not_equal_string(self):
        inp = 'LET A "hello"\nLET B "world"\nGOTO 2 IF A <> B\nEND\nPRINT "not equal string"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "not equal string")

    def test_less_than_string(self):
        inp = 'LET A "apple"\nLET B "banana"\nGOTO 2 IF A < B\nEND\nPRINT "less string"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "less string")

    def test_greater_than_string(self):
        inp = 'LET A "zebra"\nLET B "apple"\nGOTO 2 IF A > B\nEND\nPRINT "greater string"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "greater string")

    def test_mixed_types_error(self):
        inp = 'LET A 5\nLET B "text"\nGOTO 2 IF A = B\nEND\nPRINT A\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInvalidComparisonError) as e:
            interpreter = Central(run)
            interpreter.run()
        self.assertEqual(str(e.exception), "Can't compare these operands")



if __name__ == '__main__':
    unittest.main()