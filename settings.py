from pathlib import Path
from typing import Annotated

from typer import Exit, Option, Typer

from config import CONFIG_PATH, DEFAULT_NOTES_DIR, load_config, save_config

app = Typer()


@app.callback()
def config():
    """Configuration options."""


@app.command()
def create():
    """Create a new configuration."""
    config = load_config()
    save_config(config)
    print("Configuration created.")


@app.command()
def show():
    """Show the current configuration."""
    if not CONFIG_PATH.is_file():
        print("No configuration found.")
        raise Exit(1)

    config = load_config()
    print(f"Notes directory: {config.get('notes_dir', DEFAULT_NOTES_DIR)}")


@app.command()
def update(notes_dir: Annotated[Path, Option("--notes-directory", "-n", exists=True)]):
    """Setup the notes directory."""
    config = load_config()
    config["notes_dir"] = notes_dir

    save_config(config)
    print(f"Notes directory set to: {repr(notes_dir)}")
