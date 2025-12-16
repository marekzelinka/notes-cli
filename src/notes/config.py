from pathlib import Path
from typing import Annotated

from typer import Exit, Option, Typer

from notes.settings import (
    DEFAULT_NOTES_DIR,
    SETTINGS_PATH,
    load_settings,
    save_settings,
)

config_app = Typer()


@config_app.callback()
def config():
    """Configuration options."""


@config_app.command()
def create():
    """Create a new configuration."""
    settings = load_settings()
    save_settings(settings)
    print("Configuration created.")


@config_app.command()
def show():
    """Show the current configuration."""
    if not SETTINGS_PATH.is_file():
        print("No configuration found.")
        raise Exit(1)

    settings = load_settings()
    print(f"Notes directory: {settings.get('notes_dir', DEFAULT_NOTES_DIR)}")


@config_app.command()
def update(notes_dir: Annotated[Path, Option("--notes-directory", "-n", exists=True)]):
    """Setup the notes directory."""
    settings = load_settings()
    settings["notes_dir"] = notes_dir

    save_settings(settings)
    print(f"Notes directory set to: {repr(notes_dir)}")
