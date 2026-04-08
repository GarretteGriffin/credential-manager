# credential-manager — list command
# Author: Garrett Griffin
# Date: 2026-04-08

"""CLI command: credmgr list — list stored credentials (metadata only)."""

import logging

import click
from rich.console import Console

logger = logging.getLogger(__name__)
console = Console()


@click.command("list")
def list_creds() -> None:
    """List stored credentials.

    Shows service names and usernames. Passwords are never displayed
    by this command. Full inventory requires a catalog backend (planned).
    """
    # TODO: Implement credential catalog for enumeration.
    # keyring does not support listing all stored credentials natively.
    # A local SQLite catalog or config file will track known entries.
    console.print("[yellow]⚠[/yellow] Credential listing requires a catalog backend (not yet implemented).")
    console.print("    Planned: local SQLite index of stored credential metadata.")
    console.print("    For now, use [bold]credmgr get <service> <username>[/bold] to check specific credentials.")
