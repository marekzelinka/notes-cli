import json
from datetime import datetime
from pathlib import Path
from typing import Annotated

from typer import Argument, Context, Exit, Option, Typer

app = Typer()


@app.command()
def create(
    ctx: Context,
    title: Annotated[str, Argument()],
    content: Annotated[str, Option(prompt=True, help="Content of the note")],
    tags: Annotated[str, Option(help="Comma separated list of tags")],
):
    """Create a new note."""
    notes_dir = Path(ctx.obj["notes_dir"])
    note_name = f"{title}.txt"
    if (notes_dir / note_name).exists():
        print(f"Note with title {repr(title)} already exists.")
        raise Exit(1)

    note_data = {
        "content": content,
        "tags": tags.split(",") if tags else [],
        "created_at": datetime.now().isoformat(),
    }
    with open(notes_dir / note_name, "a+") as file:
        json.dump(note_data, file)

    print(f"Note {repr(title)} created.")


@app.command()
def read(ctx: Context, title: Annotated[str, Argument()]):
    """Read the note."""
    notes_dir = Path(ctx.obj["notes_dir"])
    note_name = f"{title}.txt"
    if not (notes_dir / note_name).exists():
        print(f"Note with title {repr(title)} does not exist.")
        raise Exit(1)

    with open(notes_dir / note_name, "r") as file:
        note_data = json.load(file)

    print(f"Title: {title}")
    print(f"Tags: {', '.join(note_data['tags'])}")
    print(f"Created at: {note_data['created_at']}")
    print("Content:")
    print(note_data["content"])


@app.command()
def update():
    """Update the note."""


@app.command()
def delete():
    """Delete the note."""


@app.command()
def show():
    """Show notes."""
