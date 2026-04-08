# credential-manager — vault backend
# Abstraction over credential storage (keyring, future: Azure Key Vault).
# Author: Garrett Griffin
# Date: 2026-04-08

"""Credential vault — storage and retrieval backend.

Uses the ``keyring`` library for Windows Credential Manager integration.
Future backends (Azure Key Vault, HashiCorp Vault) will implement the
same interface.
"""

import logging

import keyring

logger = logging.getLogger(__name__)

# Keyring service prefix to namespace our credentials
_SERVICE_PREFIX = "credmgr"


def _prefixed_service(service: str) -> str:
    """Build a namespaced service key for keyring storage.

    Args:
        service: The logical service name.

    Returns:
        Prefixed service key string.
    """
    return f"{_SERVICE_PREFIX}:{service}"


def store_credential(service: str, username: str, password: str) -> None:
    """Store a credential in the system keyring.

    Args:
        service: The service or system name.
        username: The account username.
        password: The secret value to store.

    Raises:
        keyring.errors.KeyringError: If the backend fails.
    """
    key = _prefixed_service(service)
    keyring.set_password(key, username, password)
    logger.info("Stored credential: service=%s, username=%s", service, username)


def get_credential(service: str, username: str) -> str | None:
    """Retrieve a credential from the system keyring.

    Args:
        service: The service or system name.
        username: The account username.

    Returns:
        The stored password, or None if not found.
    """
    key = _prefixed_service(service)
    result = keyring.get_password(key, username)
    if result is None:
        logger.warning("Credential not found: service=%s, username=%s", service, username)
    else:
        logger.debug("Retrieved credential: service=%s, username=%s", service, username)
    return result


def delete_credential(service: str, username: str) -> bool:
    """Delete a credential from the system keyring.

    Args:
        service: The service or system name.
        username: The account username.

    Returns:
        True if deleted, False if not found.
    """
    key = _prefixed_service(service)
    try:
        keyring.delete_password(key, username)
        logger.info("Deleted credential: service=%s, username=%s", service, username)
        return True
    except keyring.errors.PasswordDeleteError:
        logger.warning("Delete failed (not found): service=%s, username=%s", service, username)
        return False
