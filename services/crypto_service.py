from cryptography.fernet import Fernet
from config.settings import FERNET_KEY

class CryptoService:
    def __init__(self, key: str = FERNET_KEY) -> None:
        self._fernet = Fernet(key.encode("utf-8"))

    def encrypt(self, plain_text: str) -> str:
        return self._fernet.encrypt(plain_text.encode("utf-8")).decode("utf-8")

    def decrypt(self, cipher_text: str) -> str:
        return self._fernet.decrypt(cipher_text.encode("utf-8")).decode("utf-8")
