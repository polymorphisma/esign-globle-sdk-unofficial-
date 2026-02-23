import httpx
from typing import Any, Dict
from .exceptions import (
    eSignGlobalAPIError,
    eSignGlobalAuthenticationError,
    eSignGlobalRateLimitError,
    eSignGlobalInternalServerError,
    eSignGlobalValidationError,
)

from .models.enums import Environment

class BaseClient:
    def __init__(self, api_key: str, environment: Environment = Environment.PRODUCTION_SINGAPORE):
        self.api_key = api_key
        # Ensure we always strip trailing slashes for clean path appending later
        self.base_url = environment.value.rstrip("/")

    def _get_headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

    def _handle_response(self, response: httpx.Response) -> Any:
        try:
            response.raise_for_status()
        except httpx.HTTPStatusError as e:
            status = e.response.status_code
            if status == 400:
                raise eSignGlobalValidationError(f"Validation Error: {e.response.text}")
            elif status in (401, 403):
                raise eSignGlobalAuthenticationError(f"Authentication Error: {e.response.text}")
            elif status == 429:
                raise eSignGlobalRateLimitError(f"Rate Limit Exceeded: {e.response.text}")
            elif status >= 500:
                raise eSignGlobalInternalServerError(f"Internal Server Error: {e.response.text}")
            else:
                raise eSignGlobalAPIError(f"API Error ({status}): {e.response.text}")
        
        if response.content:
            return response.json()
        return None
