from pki_tool import generate_key

def test_key_generation():
    key = generate_key()
    assert key is not None
