from typing import List, Optional
from sqlmodel import select
from database.db import get_session
from models.vault_entry import VaultEntry
from services.crypto_service import CryptoService

class VaultService:
    def __init__(self, crypto: Optional[CryptoService] = None) -> None:
        self.crypto = crypto or CryptoService()

    def create_entry(self, service_name: str, username: str, plain_password: str) -> VaultEntry:
        entry = VaultEntry(
            service_name=service_name.strip(),
            username=username.strip(),
            encrypted_password=self.crypto.encrypt(plain_password),
        )
        with get_session() as session:
            session.add(entry)
            session.commit()
            session.refresh(entry)
            return entry

    def list_entries(self) -> List[dict]:
        with get_session() as session:
            rows = session.exec(select(VaultEntry).order_by(VaultEntry.id.desc())).all()
            return [
                {
                    "id": r.id,
                    "service_name": r.service_name,
                    "username": r.username,
                    "password": self.crypto.decrypt(r.encrypted_password),
                }
                for r in rows
            ]

    def delete_entry(self, entry_id: int) -> bool:
        with get_session() as session:
            entry = session.get(VaultEntry, entry_id)
            if not entry:
                return False
            session.delete(entry)
            session.commit()
            return True
