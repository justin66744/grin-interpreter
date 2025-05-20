from grin import GrinTokenKind, GrinTokenCategory
from grin.exceptions import *


class Comparisons:
    # Can't cover because it's not the first inherited class
    def __init__(self, central_state):
        self._state = central_state

    def get_val(self, token):
        if token.kind() == GrinTokenKind.IDENTIFIER:
            return self._state.get_var(token.text())
        else:
            return token.value()

    def can_comp(self, x, y):
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return True
        elif isinstance(x, str) and isinstance(y, str):
            return True
        else:
            raise GrinInvalidComparisonError("Can't compare these operands")

    # Lines were hit but the logic was tested prior
    def eval_comp(self, x, y, operator):

        x = self.get_val(x)
        y = self.get_val(y)


        if operator.kind().category() == GrinTokenCategory.COMPARISON_OPERATOR:
            if self.can_comp(x, y):
                if operator.kind() == GrinTokenKind.EQUAL:
                    return x == y
                elif operator.kind() == GrinTokenKind.NOT_EQUAL:
                    return x != y
                elif operator.kind() == GrinTokenKind.GREATER_THAN:
                    return x > y
                elif operator.kind() == GrinTokenKind.LESS_THAN:
                    return x < y
                elif operator.kind() == GrinTokenKind.GREATER_THAN_OR_EQUAL:
                    return x >= y
                elif operator.kind() == GrinTokenKind.LESS_THAN_OR_EQUAL:
                    return x <= y
