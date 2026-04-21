from cryptography.hazmat.primitives import hashes, serialization
from cryptography.exceptions import InvalidSignature
import hashlib

# Load public key
with open("public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

# Read PDF
with open("sample.pdf", "rb") as f:
    pdf_data = f.read()

# Read signature
with open("signature.sig", "rb") as f:
    signature = f.read()

# Hash again
pdf_hash = hashlib.sha256(pdf_data).digest()

# Verify
try:
    public_key.verify(signature, pdf_hash, hashes.SHA256())
    print("✅ Signature is VALID (PDF not tampered)")
except InvalidSignature:
    print("❌ Signature is INVALID (PDF modified)")