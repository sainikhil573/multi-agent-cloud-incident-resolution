class DiagnosticError(Exception):
    """Safe diagnostic failure without raw tool output."""

class ToolRejected(DiagnosticError):
    pass

class InvalidEvidence(DiagnosticError):
    pass

class TransportFailure(DiagnosticError):
    pass
