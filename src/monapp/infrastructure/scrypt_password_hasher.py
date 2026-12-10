import hashlib
import hmac
import os

SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1
SALT_BYTES = 16


class ScryptPasswordHasher:

    def hash_password(self, password: str) -> str:
        salt = os.urandom(SALT_BYTES)
        return f"{salt.hex()}${self._derive(password, salt).hex()}"

    def verify_password(self, password: str, hashed: str) -> bool:
        try:
            salt_hex, digest_hex = hashed.split("$")
            salt, expected = bytes.fromhex(salt_hex), bytes.fromhex(digest_hex)
        except ValueError:
            return False
        return hmac.compare_digest(self._derive(password, salt), expected)

    @staticmethod
    def _derive(password: str, salt: bytes) -> bytes:
        return hashlib.scrypt(password.encode(), salt=salt, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P)
