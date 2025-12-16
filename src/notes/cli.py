from pathlib import Path
from typing import Annotated

from typer import Context, Exit, Option, Typer

from .config import config_app
from .crud import crud_app
from .settings import APP_NAME, APP_VERSION, DEFAULT_NOTES_DIR, load_settings

app = Typer()


def version_callback(value: bool):
    if value:
        print(f"{APP_NAME} version {APP_VERSION}")

        raise Exit()


@app.callback()
def callback(
    ctx: Context,
    version: Annotated[
        bool | None, Option("--version", callback=version_callback)
    ] = None,
):
    """A simple note-taking application."""
    settings = load_settings()

    notes_dir = Path(settings.get("notes_dir", DEFAULT_NOTES_DIR))
    notes_dir.mkdir(parents=True, exist_ok=True)

    ctx.ensure_object(dict)
    ctx.obj["settings"] = settings
    ctx.obj["notes_dir"] = Path(notes_dir)


app.add_typer(crud_app)
app.add_typer(config_app, name="config")
