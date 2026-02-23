import json
from esignglobal.builder.envelope import EnvelopeBuilder
from esignglobal.models.enums import AuthMode

def main():
    print("--- eSignGlobal SDK DX Test ---")
    
    builder = EnvelopeBuilder("Partnership Agreement")
    builder.add_document("req_8f992a")
    builder.add_document("req_104xza")
    builder.add_signer(
        email="cto@example.com", 
        name="John Doe", 
        auth_mode=AuthMode.EMAIL
    )
    builder.add_cc("legal@example.com")
    
    # The magical build step
    payload = builder.build()
    
    print("\n[Flattened Inputs Given to Builder]")
    print("Documents:", builder._documents)
    
    dump = payload.model_dump(by_alias=True, exclude_none=True)
    
    print("\n[Final API-Ready JSON Payload from Pydantic]")
    print(json.dumps(dump, indent=2))
    
    # Verification
    assert dump["documents"][0]["fileKey"] == "req_8f992a"
    assert dump["documents"][1]["fileKey"] == "req_104xza"
    assert dump["signers"][0]["authMode"] == "email"
    assert dump["ccEmails"] == ["legal@example.com"]
    print("\n✅ DX Validation Succeeded! Flattened logic matches strictly nested requirements.")

if __name__ == "__main__":
    main()
