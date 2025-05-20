import unittest
from grin.parsing import *
from grin.central import *
import io
import contextlib
import sys


class TestCentral(unittest.TestCase):

    def test_arithmetic_operations(self):
        inp = 'LET A 10\nLET B 5\nADD A B\nSUB A 3\nMULT A 2\nDIV A 4\nPRINT A\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "6")

    def test_assign_var_to_var(self):
        inp = 'LET A 10\nLET B A\nPRINT B\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "10")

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

    def test_invalid_conditional_goto(self):
        inp = 'LET X 5\nLET Y 6\nGOTO 2 IF X = Y\nPRINT "NO"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "NO")



    def test_conditional_gosub(self):
        inp = 'LET X 5\nGOSUB 3 IF X > 3\nPRINT "NO"\nEND\nLET X 4\nRETURN\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "NO")

    def test_invalid_conditional_gosub(self):
        inp = 'LET X 5\nLET Y 6\nGOSUB 2 IF X = Y\nPRINT "NO"\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "NO")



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

    def test_goto_label_jumping(self):
        inp = 'LET X 1\nGOTO "SKIP"\nLET X 2\nSKIP: PRINT X\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "1")

    def test_gosub_label_jumping(self):
        inp = 'LET X 1\nGOSUB "DOUBLE"\nPRINT X\nEND\nDOUBLE: MULT X 2\nRETURN\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

        self.assertEqual(output.getvalue().strip(), "2")

    def test_string_operations(self):
        inp = 'LET S1 "Hello"\nLET S2 "World"\nADD S1 S2\nPRINT S1\n.'
        run = list(parse(inp.split('\n')))

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            interpreter = Central(run)
            interpreter.run()

    def test_out_of_bounds_error(self):
        inp = 'GOTO 10\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinOutOfBoundsError):
            interpreter = Central(run)
            interpreter.run()


    def test_infinite_goto_int_loop_error(self):
        inp = 'GOTO 0\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInfiniteLoopError):
            interpreter = Central(run)
            interpreter.run()


    def test_infinite_goto_label_loop_error(self):
        inp = 'LOOP: GOTO "LOOP"\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInfiniteLoopError):
            interpreter = Central(run)
            interpreter.run()

    def test_infinite_gosub_int_loop_error(self):
        inp = 'LET A 2\nSTART: GOSUB "START"\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInfiniteLoopError):
            interpreter = Central(run)
            interpreter.run()

    def test_infinite_gosub_label_loop_error(self):
        inp = 'LET A 0\nGOSUB A\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInfiniteLoopError):
            interpreter = Central(run)
            interpreter.run()

    def test_goto_invalid_label_error(self):
        inp = 'GOTO "NONEXISTENT"\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInvalidLabelError):
            interpreter = Central(run)
            interpreter.run()

    def test_gosub_invalid_label_error(self):
        inp = 'GOSUB "MISSING"\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInvalidLabelError):
            interpreter = Central(run)
            interpreter.run()

    def test_invalid_goto_jump_type_error(self):
        inp = 'LET X 3.14\nGOTO X\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInvalidJumpTypeError):
            interpreter = Central(run)
            interpreter.run()

    def test_invalid_gosub_jump_type_error(self):
        inp = 'LET Y 1.1\nGOSUB Y\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinInvalidJumpTypeError):
            interpreter = Central(run)
            interpreter.run()

    def test_gosub_no_return_error(self):
        inp = 'PRINT "END"\nRETURN\n.'
        run = list(parse(inp.split('\n')))

        with self.assertRaises(GrinReturnNoGosubError):
            interpreter = Central(run)
            interpreter.run()

if __name__ == '__main__':
    unittest.main()