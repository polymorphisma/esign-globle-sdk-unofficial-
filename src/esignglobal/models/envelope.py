from typing import List, Optional, Any
from pydantic import Field, field_validator
from .enums import NotificationLanguage, AuthMode, FieldType
from .common import eSignGlobalBaseModel

class FileReference(eSignGlobalBaseModel):
    file_key: str = Field(..., alias="fileKey")

class DocumentField(eSignGlobalBaseModel):
    field_type: FieldType = Field(..., alias="fieldType")
    page: int
    x: float
    y: float
    width: Optional[float] = None
    height: Optional[float] = None

class SealInfo(eSignGlobalBaseModel):
    seal_id: str = Field(..., alias="sealId")

class SignerInfo(eSignGlobalBaseModel):
    email: str
    name: str
    auth_mode: AuthMode = Field(default=AuthMode.EMAIL, alias="authMode")
    fields: Optional[List[DocumentField]] = None

class EnvelopeCreateRequest(eSignGlobalBaseModel):
    name: str
    documents: List[FileReference]
    signers: List[SignerInfo]
    cc_emails: Optional[List[str]] = Field(default=None, alias="ccEmails")
    language: NotificationLanguage = Field(default=NotificationLanguage.EN)

    @field_validator("documents", mode="before")
    @classmethod
    def flatten_documents(cls, v: Any) -> Any:
        """
        DX Magic Layer Validator.
        Allows developers to pass a plain list of file IDs `["doc_id_1"]` 
        and automatically formats it to the deeply nested `[{"fileKey": "doc_id_1"}]` 
        expected by the API.
        """
        if not v:
            return v
        
        processed = []
        for item in v:
            if isinstance(item, str):
                processed.append({"fileKey": item})
            else:
                processed.append(item)
        return processed
