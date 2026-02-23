import os
import hmac
import hashlib
from esignglobal.models.enums import AuthMode
from esignglobal.resources.webhooks import WebhooksResource
from esignglobal.exceptions import eSignGlobalValidationError

def test_enums():
    print(f"--- Testing Expanded Enums ---")
    print(f"AuthMode.SINGPASS: {AuthMode.SINGPASS}")
    print(f"AuthMode.VIDA: {AuthMode.VIDA}")
    assert AuthMode.SINGPASS.value == "singpass"
    assert AuthMode.VIDA.value == "vida"
    print("✅ Regional AuthModes successfully mapped.")

def test_webhook_crypto():
    print(f"\n--- Testing Webhook HMAC Validation ---")
    secret = "whsec_super_secret_key"
    payload = '{"event": "envelope.completed", "workspaceId": "ws_123", "data": {"envelopeId": "env_abc"}, "timestamp": 1234567890}'
    
    # Generate valid signature
    valid_signature = hmac.new(
        secret.encode('utf-8'),
        msg=payload.encode('utf-8'),
        digestmod=hashlib.sha256
    ).hexdigest()

    try:
        event = WebhooksResource.construct_event(payload, valid_signature, secret)
        print(f"✅ Webhook Event Parsed Successfully: {event.event} for workspace {event.workspace_id}")
    except Exception as e:
        print(f"❌ Failed to parse valid webhook: {e}")
        assert False

    # Generate invalid signature testing
    try:
        invalid_signature = "bad_signature_hash_here"
        WebhooksResource.construct_event(payload, invalid_signature, secret)
        print("❌ Security Flaw: Allowed an invalid signature to pass.")
        assert False
    except eSignGlobalValidationError as e:
        print(f"✅ Crypto validation correctly rejected tampered payload: {e}")

if __name__ == "__main__":
    test_enums()
    test_webhook_crypto()
