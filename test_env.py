from esignglobal import eSignGlobal, Environment

def test_environments():
    print("--- Testing Native Environment Management ---")
    
    # Test Sandbox
    client_sandbox = eSignGlobal("test_key", environment=Environment.SANDBOX)
    print(f"Sandbox URL: {client_sandbox.base_url}")
    assert client_sandbox.base_url == "https://openapi-sml.esignglobal.com/v1"
    
    # Test Production Europe
    client_eu = eSignGlobal("test_key", environment=Environment.PRODUCTION_EU)
    print(f"EU Production URL: {client_eu.base_url}")
    assert client_eu.base_url == "https://openapi-eu1.esignglobal.com/v1"

    print("✅ Regional environment binding successful.")

if __name__ == "__main__":
    test_environments()
