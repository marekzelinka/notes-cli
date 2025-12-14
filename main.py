from typing import Annotated

from typer import Exit, Option, Typer

import notes
import settings
from config import __version__

app = Typer()


def version_callback(value: bool):
    if value:
        print(f"My Notes CLI Version: {__version__}")

        raise Exit()


@app.callback()
def main(
    version: Annotated[
        bool | None, Option("--version", callback=version_callback)
    ] = None,
):
    """A simple note-taking application."""


app.add_typer(notes.notes_app, name="notes")
app.add_typer(settings.config_app, name="config")


if __name__ == "__main__":
    app()
