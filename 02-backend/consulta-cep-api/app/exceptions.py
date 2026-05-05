class InvalidCepError(ValueError):
    """Raised when the CEP format is invalid."""


class CepNotFoundError(LookupError):
    """Raised when the CEP does not exist upstream."""


class UpstreamServiceError(RuntimeError):
    """Raised when the upstream service fails."""
