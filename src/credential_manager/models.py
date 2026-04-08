# credential-manager — Pydantic models
# Validated data structures for credentials and audit records.
# Author: Garrett Griffin
# Date: 2026-04-08

"""Data models for credential-manager.

Uses Pydantic BaseModel for validated, serializable credential records.
"""

import logging
from datetime import UTC, datetime

from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)


class Credential(BaseModel):
    """A stored credential record.

    Attributes:
        service: The service or system name (e.g., 'ad-svc-backup').
        username: The account username or identifier.
        created_at: When the credential was first stored.
        rotated_at: When the credential was last rotated.
        expires_at: Optional expiration timestamp.
        tags: Optional key-value metadata for categorization.
    """

    service: str = Field(..., min_length=1, description="Service or system name")
    username: str = Field(..., min_length=1, description="Account username")
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    rotated_at: datetime | None = None
    expires_at: datetime | None = None
    tags: dict[str, str] = Field(default_factory=dict)

    @property
    def age_days(self) -> int:
        """Number of days since the credential was created or last rotated.

        Returns:
            Age in days from the most recent rotation or creation date.
        """
        reference = self.rotated_at or self.created_at
        delta = datetime.now(UTC) - reference
        return delta.days

    @property
    def is_expired(self) -> bool:
        """Check if the credential has passed its expiration date.

        Returns:
            True if expires_at is set and in the past.
        """
        if self.expires_at is None:
            return False
        return datetime.now(UTC) > self.expires_at


class AuditEntry(BaseModel):
    """An audit log entry for credential operations.

    Attributes:
        action: The operation performed (store, get, rotate, delete).
        service: The target service name.
        username: The target account.
        timestamp: When the action occurred.
        actor: Who performed the action.
        detail: Optional additional context.
    """

    action: str = Field(..., description="Operation: store, get, rotate, delete")
    service: str
    username: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))
    actor: str = Field(default_factory=lambda: "credmgr-cli")
    detail: str | None = None
