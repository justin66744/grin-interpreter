# project3.py
#
# ICS 33 Spring 2025
# Project 3: Why Not Smile?
#
# The main module that executes your Grin interpreter.
#
# WHAT YOU NEED TO DO: You'll need to implement the outermost shell of your
# program here, but consider how you can keep this part as simple as possible,
# offloading as much of the complexity as you can into additional modules in
# the 'grin' package, isolated in a way that allows you to unit test them.

import grin
from grin.parsing import *
from grin.central import Central

def get_inp():
    final = []
    curr = 1
    while True:
        line = input()
        if line.strip() == '.':
            break
        else:
            final.append(line)
            try:
                list(parse(final))
            except:
                raise GrinParseError('Invalid input', curr)
        curr += 1
    final = list(parse(final))
    return final

def main() -> None:
    inp = Central(get_inp())
    inp.run()




if __name__ == '__main__':
    main()
