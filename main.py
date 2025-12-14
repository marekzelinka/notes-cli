from pathlib import Path
from typing import Annotated

from typer import Context, Exit, Option, Typer

import notes
import settings
from config import DEFAULT_NOTES_DIR, VERSION, load_config

app = Typer()


def version_callback(value: bool):
    if value:
        print(f"My Notes CLI Version: {VERSION}")

        raise Exit()


@app.callback()
def main(
    ctx: Context,
    version: Annotated[
        bool | None, Option("--version", callback=version_callback)
    ] = None,
):
    """A simple note-taking application."""
    config = load_config()

    notes_dir = config.get("notes_dir", DEFAULT_NOTES_DIR)

    ctx.ensure_object(dict)
    ctx.obj["config"] = config
    ctx.obj["notes_dir"] = Path(notes_dir)


app.add_typer(notes.app, name="notes")
app.add_typer(settings.app, name="config")


if __name__ == "__main__":
    app()
