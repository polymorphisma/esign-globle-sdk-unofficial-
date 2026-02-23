from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..client import eSignGlobal, AsyncESignGlobal

class TemplateResource:
    def __init__(self, client: "eSignGlobal"):
        self._client = client
        
    def send(self, template_id: str, payload: dict):
        """Send an envelope originating from a saved Template."""
        return self._client.request("POST", f"/template/{template_id}/send", json=payload)

class AsyncTemplateResource:
    def __init__(self, client: "AsyncESignGlobal"):
        self._client = client
        
    async def send(self, template_id: str, payload: dict):
        """Send an envelope originating from a saved Template."""
        return await self._client.request("POST", f"/template/{template_id}/send", json=payload)
