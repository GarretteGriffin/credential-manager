# credential-manager — model tests
# Author: Garrett Griffin
# Date: 2026-04-08

"""Tests for credential-manager Pydantic models."""

from datetime import UTC, datetime, timedelta

import pytest
from pydantic import ValidationError

from credential_manager.models import AuditEntry, Credential


class TestCredentialModel:
    """Validate Credential model behavior."""

    def test_create_minimal(self) -> None:
        """Minimal credential requires only service and username."""
        cred = Credential(service="ad-backup", username="svc-backup")
        assert cred.service == "ad-backup"
        assert cred.username == "svc-backup"
        assert cred.created_at is not None
        assert cred.rotated_at is None
        assert cred.expires_at is None
        assert cred.tags == {}

    def test_age_days_from_creation(self) -> None:
        """Age computed from created_at when no rotation."""
        past = datetime.now(UTC) - timedelta(days=30)
        cred = Credential(service="test", username="user", created_at=past)
        assert cred.age_days >= 30

    def test_age_days_from_rotation(self) -> None:
        """Age computed from rotated_at when present."""
        old_create = datetime.now(UTC) - timedelta(days=90)
        recent_rotate = datetime.now(UTC) - timedelta(days=5)
        cred = Credential(
            service="test",
            username="user",
            created_at=old_create,
            rotated_at=recent_rotate,
        )
        assert cred.age_days >= 5
        assert cred.age_days < 90

    def test_is_expired_true(self) -> None:
        """Credential with past expiration is expired."""
        past = datetime.now(UTC) - timedelta(days=1)
        cred = Credential(service="test", username="user", expires_at=past)
        assert cred.is_expired is True

    def test_is_expired_false(self) -> None:
        """Credential with future expiration is not expired."""
        future = datetime.now(UTC) + timedelta(days=30)
        cred = Credential(service="test", username="user", expires_at=future)
        assert cred.is_expired is False

    def test_is_expired_none(self) -> None:
        """Credential with no expiration is never expired."""
        cred = Credential(service="test", username="user")
        assert cred.is_expired is False

    def test_tags(self) -> None:
        """Tags are stored as string dict."""
        cred = Credential(
            service="ad-svc",
            username="admin",
            tags={"site": "clinton", "env": "prod"},
        )
        assert cred.tags["site"] == "clinton"
        assert cred.tags["env"] == "prod"

    def test_empty_service_rejected(self) -> None:
        """Empty service string is rejected by min_length=1."""
        with pytest.raises(ValidationError):
            Credential(service="", username="user")

    def test_empty_username_rejected(self) -> None:
        """Empty username string is rejected by min_length=1."""
        with pytest.raises(ValidationError):
            Credential(service="svc", username="")


class TestAuditEntryModel:
    """Validate AuditEntry model behavior."""

    def test_create_minimal(self) -> None:
        """Minimal audit entry needs action, service, username."""
        entry = AuditEntry(action="store", service="test", username="user")
        assert entry.action == "store"
        assert entry.actor == "credmgr-cli"
        assert entry.timestamp is not None
        assert entry.detail is None

    def test_custom_actor(self) -> None:
        """Actor can be overridden."""
        entry = AuditEntry(
            action="rotate",
            service="ad-svc",
            username="admin",
            actor="scheduled-job",
        )
        assert entry.actor == "scheduled-job"

    def test_detail_field(self) -> None:
        """Optional detail captures context."""
        entry = AuditEntry(
            action="delete",
            service="old-svc",
            username="legacy",
            detail="Decommissioned per RITM0012345",
        )
        assert "RITM0012345" in entry.detail
