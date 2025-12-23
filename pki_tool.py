from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

def generate_key():
    key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    return key

if __name__ == "__main__":
    key = generate_key()
    print("PKI Key generated successfully")
