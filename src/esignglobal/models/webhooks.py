from typing import Any, Dict
from pydantic import Field
from .common import eSignGlobalBaseModel

class WebhookEvent(eSignGlobalBaseModel):
    """Represents a validated webhook payload from eSignGlobal."""
    event: str
    workspace_id: str = Field(..., alias="workspaceId")
    data: Dict[str, Any]
    timestamp: int
