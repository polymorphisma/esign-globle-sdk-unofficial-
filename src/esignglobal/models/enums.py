from enum import Enum

class Environment(str, Enum):
    """Available eSignGlobal API Environments."""
    SANDBOX = "https://openapi-sml.esignglobal.com/v1"
    PRODUCTION_HONG_KONG = "https://openapi-as1.esignglobal.com/v1"
    PRODUCTION_SINGAPORE = "https://openapi-as2.esignglobal.com/v1"
    PRODUCTION_EU = "https://openapi-eu1.esignglobal.com/v1"

class AuthMode(str, Enum):
    """Authentication modes for signers."""
    EMAIL = "email"
    SMS = "sms"
    ANY = "any"
    SINGPASS = "singpass"
    EMDHA = "emdha"
    VNPT = "vnpt"
    VIDA = "vida"
    ACCESS_CODE = "access_code"
    ID_VERIFICATION = "id_verification"

class FieldType(str, Enum):
    """Types of fields that can be placed on a document."""
    SIGNATURE = "signature"
    TEXT = "text"
    DATE = "date"
    CHECKBOX = "checkbox"
