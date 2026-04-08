# credential-manager — configuration
# Loads settings from environment and config file.
# Author: Garrett Griffin
# Date: 2026-04-08

"""Configuration loading for credential-manager.

Reads settings from environment variables with sensible defaults.
Config file support (TOML) is planned for a future release.
"""

import logging
import os
from dataclasses import dataclass, field
from pathlib import Path

logger = logging.getLogger(__name__)

# Default config directory: %LOCALAPPDATA%\credential-manager
_DEFAULT_CONFIG_DIR = Path(
    os.environ.get("CREDMGR_CONFIG_DIR", "")
    or Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local")) / "credential-manager"
)


@dataclass(frozen=True)
class Config:
    """Application configuration.

    Attributes:
        config_dir: Directory for config files and local state.
        backend: Credential storage backend name (default: keyring).
        log_level: Logging level string.
    """

    config_dir: Path = field(default_factory=lambda: _DEFAULT_CONFIG_DIR)
    backend: str = field(default_factory=lambda: os.environ.get("CREDMGR_BACKEND", "keyring"))
    log_level: str = field(default_factory=lambda: os.environ.get("CREDMGR_LOG_LEVEL", "INFO"))

    def ensure_config_dir(self) -> Path:
        """Create config directory if it doesn't exist.

        Returns:
            The config directory path.
        """
        self.config_dir.mkdir(parents=True, exist_ok=True)
        logger.debug("Config directory: %s", self.config_dir)
        return self.config_dir


def load_config() -> Config:
    """Load configuration from environment.

    Returns:
        A Config instance with current settings.
    """
    cfg = Config()
    logger.debug("Loaded config: backend=%s, config_dir=%s", cfg.backend, cfg.config_dir)
    return cfg
