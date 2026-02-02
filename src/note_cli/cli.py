from pathlib import Path
from typing import Annotated

from typer import Context, Exit, Option, Typer

from note_cli import bulk_crud, config, crud
from note_cli.settings import APP_NAME, APP_VERSION, DEFAULT_NOTES_DIR, load_settings

app = Typer()


def version_callback(value: bool) -> None:
    if value:
        print(f"{APP_NAME} version {APP_VERSION}")

        raise Exit()


@app.callback()
def cli(
    ctx: Context,
    version: Annotated[
        bool | None, Option("--version", callback=version_callback)
    ] = None,
) -> None:
    """A simple note-taking application."""
    settings = load_settings()

    notes_dir = Path(settings.get("notes_dir", DEFAULT_NOTES_DIR))
    notes_dir.mkdir(parents=True, exist_ok=True)

    ctx.ensure_object(dict)
    ctx.obj["settings"] = settings
    ctx.obj["notes_dir"] = Path(notes_dir)


app.add_typer(crud.app)
app.add_typer(bulk_crud.app, name="bulk")
app.add_typer(config.app, name="config")
