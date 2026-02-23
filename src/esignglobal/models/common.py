from pydantic import BaseModel, ConfigDict

class eSignGlobalBaseModel(BaseModel):
    """Base model for all eSignGlobal resources with standard configuration."""
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True,
        validate_assignment=True
    )
