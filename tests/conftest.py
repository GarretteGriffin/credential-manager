# credential-manager — test fixtures
# Author: Garrett Griffin
# Date: 2026-04-08

"""Shared pytest fixtures for credential-manager tests."""

import pytest


@pytest.fixture
def sample_cred_data() -> dict[str, str]:
    """Provide a standard test credential dict.

    Returns:
        Dict with service, username, and password keys.
    """
    return {
        "service": "test-service",
        "username": "svc-test-account",
        "password": "S3cureP@ssw0rd!",
    }
