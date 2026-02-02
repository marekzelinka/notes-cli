from pathlib import Path
from typing import Annotated

from typer import Exit, Option, Typer

from note_cli.settings import (
    DEFAULT_NOTES_DIR,
    SETTINGS_PATH,
    load_settings,
    save_settings,
)

app = Typer()


@app.callback()
def config() -> None:
    """Configuration options."""


@app.command()
def create() -> None:
    """Create a new configuration."""
    settings = load_settings()
    save_settings(settings)

    print("Configuration created.")


@app.command()
def show() -> None:
    """Show the current configuration."""
    if not SETTINGS_PATH.is_file():
        print("No configuration found.")

        raise Exit(1)

    settings = load_settings()

    print(f"Notes directory: {settings.get('notes_dir', DEFAULT_NOTES_DIR)}")


@app.command()
def update(
    notes_dir: Annotated[Path, Option("--notes-directory", "-n", exists=True)],
) -> None:
    """Setup the notes directory."""
    settings = load_settings()
    settings["notes_dir"] = str(notes_dir)

    save_settings(settings)
    print(f"Notes directory set to: {notes_dir!r}")
