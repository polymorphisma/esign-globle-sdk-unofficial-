import hmac
import hashlib
import json
from typing import TYPE_CHECKING, Any, Dict
from ..exceptions import eSignGlobalValidationError
from ..models.webhooks import WebhookEvent

if TYPE_CHECKING:
    from ..client import eSignGlobal, AsyncESignGlobal

class WebhooksResource:
    """Helper module for verifying and parsing eSignGlobal Webhook events."""
    
    def __init__(self, client: "eSignGlobal"):
        self._client = client

    @staticmethod
    def construct_event(payload: str | bytes, signature_header: str, secret: str) -> WebhookEvent:
        """
        Cryptographically verifies the authenticity of a webhook event payload.
        Raises `eSignGlobalValidationError` if the signed payload does not match the header signature.
        """
        if isinstance(payload, str):
            payload = payload.encode('utf-8')
            
        secret_bytes = secret.encode('utf-8')
        
        # Calculate expected HMAC-SHA256 signature
        expected_sig = hmac.new(
            secret_bytes,
            msg=payload,
            digestmod=hashlib.sha256
        ).hexdigest()
        
        # Constant-time comparison to prevent timing attacks
        if not hmac.compare_digest(expected_sig, signature_header):
            raise eSignGlobalValidationError("Webhook signature validation failed. Payload may have been tampered with or secret is incorrect.")
            
        return WebhookEvent.model_validate_json(payload)

class AsyncWebhooksResource:
    """Helper module for verifying and parsing eSignGlobal Webhook events asynchronously."""
    
    def __init__(self, client: "AsyncESignGlobal"):
        self._client = client

    @staticmethod
    def construct_event(payload: str | bytes, signature_header: str, secret: str) -> WebhookEvent:
        # Re-use the synchronous validation logic
        return WebhooksResource.construct_event(payload, signature_header, secret)
