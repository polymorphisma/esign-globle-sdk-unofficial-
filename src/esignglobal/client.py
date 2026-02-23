import httpx
from typing import Any
from ._client import BaseClient
from .models.enums import Environment
from .resources.envelope import EnvelopeResource, AsyncEnvelopeResource
from .resources.template import TemplateResource, AsyncTemplateResource
from .resources.webhooks import WebhooksResource, AsyncWebhooksResource


class eSignGlobal(BaseClient):
    """Synchronous client for the eSignGlobal API."""
    
    def __init__(self, api_key: str, environment: Environment = Environment.PRODUCTION_SINGAPORE):
        super().__init__(api_key, environment)
        self._http_client = httpx.Client(base_url=self.base_url, headers=self._get_headers())
        self.envelope = EnvelopeResource(self)
        self.template = TemplateResource(self)
        self.webhooks = WebhooksResource(self)

    def request(self, method: str, path: str, **kwargs: Any) -> Any:
        response = self._http_client.request(method, path, **kwargs)
        return self._handle_response(response)
        
    def close(self):
        self._http_client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

class AsyncESignGlobal(BaseClient):
    """Asynchronous client for the eSignGlobal API."""

    def __init__(self, api_key: str, environment: Environment = Environment.PRODUCTION_SINGAPORE):
        super().__init__(api_key, environment)
        self._http_client = httpx.AsyncClient(base_url=self.base_url, headers=self._get_headers())
        self.envelope = AsyncEnvelopeResource(self)
        self.template = AsyncTemplateResource(self)
        self.webhooks = AsyncWebhooksResource(self)

    async def request(self, method: str, path: str, **kwargs: Any) -> Any:
        response = await self._http_client.request(method, path, **kwargs)
        return self._handle_response(response)
        
    async def close(self):
        await self._http_client.aclose()

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()
