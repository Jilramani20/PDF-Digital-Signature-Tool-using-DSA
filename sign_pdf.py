from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import dsa
import hashlib

# Load private key
with open("private_key.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(f.read(), password=None)

# Read PDF file
with open("sample.pdf", "rb") as f:
    pdf_data = f.read()

# Hash the PDF
pdf_hash = hashlib.sha256(pdf_data).digest()

# Sign the hash
signature = private_key.sign(pdf_hash, hashes.SHA256())

# Save signature
with open("signature.sig", "wb") as f:
    f.write(signature)

print("PDF signed successfully!")