class eSignGlobalAPIError(Exception):
    """Base exception for all eSignGlobal SDK errors."""
    pass

class eSignGlobalAuthenticationError(eSignGlobalAPIError):
    """Raised when authentication fails (e.g., invalid/missing API key)."""
    pass

class eSignGlobalRateLimitError(eSignGlobalAPIError):
    """Raised when the API returns a 429 Too Many Requests status."""
    pass

class eSignGlobalInternalServerError(eSignGlobalAPIError):
    """Raised when the API returns a 5xx Internal Server Error."""
    pass

class eSignGlobalValidationError(eSignGlobalAPIError):
    """Raised when the API returns a 400 Bad Request, or SDK-side validation fails."""
    pass
