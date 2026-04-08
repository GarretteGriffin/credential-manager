# credential-manager — get command
# Author: Garrett Griffin
# Date: 2026-04-08

"""CLI command: credmgr get — retrieve a credential from the vault."""

import logging

import click
from rich.console import Console

from credential_manager import vault

logger = logging.getLogger(__name__)
console = Console()


@click.command()
@click.argument("service")
@click.argument("username")
@click.option("--show", "-s", is_flag=True, help="Print the password to stdout (use with caution).")
def get(service: str, username: str, show: bool) -> None:
    """Retrieve a credential from the vault.

    SERVICE is the target system name.
    USERNAME is the account identifier.
    """
    password = vault.get_credential(service, username)
    if password is None:
        console.print(f"[yellow]⚠[/yellow] No credential found: {service} / {username}")
        raise SystemExit(1)

    if show:
        # Intentional: user explicitly asked for plaintext output
        click.echo(password)
    else:
        console.print(f"[green]✓[/green] Credential exists: {service} / {username} (use --show to reveal)")
