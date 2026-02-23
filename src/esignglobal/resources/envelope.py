from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..client import eSignGlobal, AsyncESignGlobal

class EnvelopeResource:
    def __init__(self, client: "eSignGlobal"):
        self._client = client
        
    def create_and_start(self, payload: dict):
        return self._client.request("POST", "/envelope/createAndStart", json=payload)

class AsyncEnvelopeResource:
    def __init__(self, client: "AsyncESignGlobal"):
        self._client = client
        
    async def create_and_start(self, payload: dict):
        return await self._client.request("POST", "/envelope/createAndStart", json=payload)
