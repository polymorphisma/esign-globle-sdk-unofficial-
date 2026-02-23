from typing import List, Optional
from ..models.envelope import EnvelopeCreateRequest, SignerInfo, DocumentField
from ..models.enums import NotificationLanguage, FieldType, AuthMode

class EnvelopeBuilder:
    def __init__(self, name: str):
        self._name = name
        self._documents: List[str] = []
        self._signers: List[SignerInfo] = []
        self._cc_emails: List[str] = []
        self._language: NotificationLanguage = NotificationLanguage.EN

    def add_document(self, file_id: str) -> "EnvelopeBuilder":
        """Add a document to the envelope using its flat file ID.
        The underlying Pydantic model will automatically format this into the required API nesting.
        """
        self._documents.append(file_id)
        return self

    def add_signer(
        self, 
        email: str, 
        name: str, 
        auth_mode: AuthMode = AuthMode.EMAIL,
        fields: Optional[List[DocumentField]] = None
    ) -> "EnvelopeBuilder":
        """Add a signer to the envelope with their authentication mode and placement fields."""
        signer = SignerInfo(
            email=email,
            name=name,
            auth_mode=auth_mode,
            fields=fields
        )
        self._signers.append(signer)
        return self

    def add_cc(self, email: str) -> "EnvelopeBuilder":
        """Add a CC recipient."""
        self._cc_emails.append(email)
        return self

    def set_language(self, language: NotificationLanguage) -> "EnvelopeBuilder":
        """Set the notification language for the envelope emails."""
        self._language = language
        return self

    def build(self) -> EnvelopeCreateRequest:
        """Constructs and validates the final Pydantic model for the API request."""
        return EnvelopeCreateRequest(
            name=self._name,
            documents=self._documents,  # Passed as flat strings; DX validator handles nesting
            signers=self._signers,
            cc_emails=self._cc_emails if self._cc_emails else None,
            language=self._language
        )
