# credential-manager — store command
# Author: Garrett Griffin
# Date: 2026-04-08

"""CLI command: credmgr store — save a credential to the vault."""

import logging

import click
from rich.console import Console

from credential_manager import vault

logger = logging.getLogger(__name__)
console = Console()


@click.command()
@click.argument("service")
@click.argument("username")
@click.option("--password", "-p", prompt=True, hide_input=True, confirmation_prompt=True,
              help="The credential secret. Prompted securely if omitted.")
def store(service: str, username: str, password: str) -> None:
    """Store a credential in the vault.

    SERVICE is the target system name (e.g., 'ad-svc-backup').
    USERNAME is the account identifier.
    """
    try:
        vault.store_credential(service, username, password)
        console.print(f"[green]✓[/green] Stored credential: {service} / {username}")
    except Exception as exc:
        logger.exception("Failed to store credential")
        console.print(f"[red]✗[/red] Failed to store: {exc}")
        raise SystemExit(1) from exc
