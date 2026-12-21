import sys
sys.path.insert(0, r'D:\ATLAS\SYSTEMS\DISCORD_MANAGER\scripts')
from discord_api import redact_token

# Test token redaction
text = 'Bot MTIzNDU2Nzg5MDEyMzQ1Njc4.GhIjKl.MnOpQrStUvWxYz0123456789'
print('Original:', text)
print('Redacted:', redact_token(text))

# Test with self._token replacement
class MockClient:
    def __init__(self, token):
        self._token = token
    
    def _request(self):
        pass

client = MockClient('MTIzNDU2Nzg5MDEyMzQ1Njc4.GhIjKl.MnOpQrStUvWxYz0123456789')
safe_body = 'Bot MTIzNDU2Nzg5MDEyMzQ1Njc4.GhIjKl.MnOpQrStUvWxYz0123456789'
if client._token:
    safe_body = safe_body.replace(client._token, "[REDACTED]")
print('After replace:', safe_body)