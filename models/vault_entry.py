from datetime import datetime, timezone
from typing import Optional
from sqlmodel import Field, SQLModel

class VaultEntry(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    service_name: str = Field(index=True)
    username: str
    encrypted_password: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
