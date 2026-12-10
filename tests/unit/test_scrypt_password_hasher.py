from src.monapp.infrastructure.scrypt_password_hasher import ScryptPasswordHasher

hasher = ScryptPasswordHasher()


def test_verify_accepts_the_right_password():
    hashed = hasher.hash_password("motdepasse1")
    assert hasher.verify_password("motdepasse1", hashed) is True


def test_verify_rejects_a_wrong_password():
    hashed = hasher.hash_password("motdepasse1")
    assert hasher.verify_password("motdepasse2", hashed) is False


def test_hash_does_not_contain_the_password():
    assert "motdepasse1" not in hasher.hash_password("motdepasse1")


def test_same_password_gives_different_hashes_thanks_to_the_salt():
    first = hasher.hash_password("motdepasse1")
    second = hasher.hash_password("motdepasse1")
    assert first != second


def test_verify_rejects_a_malformed_hash():
    assert hasher.verify_password("motdepasse1", "n-importe-quoi") is False
