from cryptography.fernet import Fernet
import base64
import hashlib


class VernamCipher:
    @staticmethod
    def encrypt(data: bytes, key: str) -> bytes:
        key_bytes = key.encode()
        if not key_bytes:
            raise ValueError('Ключ пустой')
        result = bytearray(len(data))
        for i in range(len(data)):
            result[i] = data[i] ^ key_bytes[i % len(key_bytes)]
        return bytes(result)

    @staticmethod
    def decrypt(data: bytes, key: str) -> bytes:
        # Для Vernam XOR шифрование и дешифрование идентичны
        return VernamCipher.encrypt(data, key)

class FernetCipher:
    @staticmethod
    def _derive_key(password: str) -> bytes:
        hash_bytes = hashlib.sha256(password.encode()).digest()
        return base64.urlsafe_b64encode(hash_bytes)

    @staticmethod
    def encrypt(data: bytes, password: str) -> bytes:
        key = FernetCipher._derive_key(password)
        fernet = Fernet(key)
        return fernet.encrypt(data)

    @staticmethod
    def decrypt(data: bytes, password: str) -> bytes:
        key = FernetCipher._derive_key(password)
        fernet = Fernet(key)
        return fernet.decrypt(data)
