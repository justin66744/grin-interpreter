class GrinError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)

class GrinInputError(GrinError):
    pass

class GrinEmptyProgramError(GrinError):
    pass

class GrinInvalidStatementError(GrinError):
    pass

class GrinInvalidINNUMError(GrinInputError):
    pass

class GrinEmptyINNUMError(GrinInputError):
    pass

class GrinNegativeJumpError(GrinError):
    pass

class GrinOutOfBoundsError(GrinError):
    pass

class GrinInfiniteLoopError(GrinError):
    pass

class GrinInvalidLabelError(GrinError):
    pass

class GrinInvalidJumpTypeError(GrinError):
    pass

class GrinReturnNoGosubError(GrinError):
    pass

class GrinDivisionByZeroError(GrinError):
    pass

class GrinNegativeStrMultError(GrinError):
    pass

class GrinInvalidOperandsError(GrinError):
    pass

class GrinInvalidOperatorError(GrinError):
    pass

class GrinInvalidComparisonError(GrinError):
    pass