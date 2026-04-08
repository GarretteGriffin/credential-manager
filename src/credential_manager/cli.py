# credential-manager — CLI entry point
# Click-based command group for credential operations.
# Author: Garrett Griffin
# Date: 2026-04-08

"""CLI entry point for credential-manager.

Usage:
    credmgr --help
    credmgr store <service> <username>
    credmgr get <service> <username>
    credmgr list
"""

import logging

import click

from credential_manager import __version__
from credential_manager.commands import get, list_creds, store

logger = logging.getLogger(__name__)


@click.group()
@click.version_option(version=__version__, prog_name="credmgr")
@click.option("--verbose", "-v", is_flag=True, help="Enable debug logging.")
@click.pass_context
def main(ctx: click.Context, verbose: bool) -> None:
    """Credential Manager — vault, rotate, and audit credentials.

    Windows-first CLI tool for managing service account credentials
    across Active Directory, Azure, and local systems.
    """
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(name)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    ctx.ensure_object(dict)
    logger.debug("credential-manager %s starting (verbose=%s)", __version__, verbose)


# Register subcommands
main.add_command(store.store)
main.add_command(get.get)
main.add_command(list_creds.list_creds, name="list")


if __name__ == "__main__":
    main()
