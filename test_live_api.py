import os
from esignglobal import eSignGlobal, Environment
from esignglobal.builder import EnvelopeBuilder
from esignglobal.models.enums import AuthMode

def test_live_sandbox():
    """
    Run this script once you have the Sandbox AppId/Secret/Key.
    NOTE: Depending on how their auth works, api_key might need to be replaced 
    with `app_id` and `app_secret` later, but for now we are testing the endpoint.
    """
    API_KEY = os.getenv("ESIGN_API_KEY", "your_sandbox_api_key_here")
    
    if API_KEY == "your_sandbox_api_key_here":
        print("⚠️ Please set your ESIGN_API_KEY to test the live Sandbox API.")
        return

    print("--- LIVE SANDBOX API TEST ---")
    
    # 1. Build the payload
    builder = EnvelopeBuilder("Test Live Envelope")
    # Replace these IDs with actual valid document IDs from your sandbox workspace
    builder.add_document("sample_doc_id_1")
    builder.add_signer(email="test@example.com", name="Test Signer", auth_mode=AuthMode.EMAIL)

    payload = builder.build().model_dump(by_alias=True, exclude_none=True)
    
    # 2. Fire to Sandbox
    try:
        with eSignGlobal(api_key=API_KEY, environment=Environment.SANDBOX) as client:
            print(f"Sending request to: {client.base_url}/envelope/createAndStart")
            response = client.envelope.create_and_start(payload)
            print("✅ Success! Live API Response:")
            print(response)
    except Exception as e:
        print(f"❌ API Call Failed: {e}")

if __name__ == "__main__":
    test_live_sandbox()
