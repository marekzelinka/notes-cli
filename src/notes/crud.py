import json
import os
from datetime import datetime
from pathlib import Path
from typing import Annotated

from typer import Argument, Context, Exit, Option, Typer

crud_app = Typer()


@crud_app.command()
def create(
    ctx: Context,
    title: Annotated[str, Argument()],
    content: Annotated[str, Option(prompt=True, help="Content of the note")],
    tags: Annotated[str | None, Option(help="Comma separated list of tags")] = None,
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
    with open(notes_dir / note_name, "a+") as f:
        json.dump(note_data, f)

    print(f"Note {repr(title)} created.")


@crud_app.command()
def read(ctx: Context, title: Annotated[str, Argument()]):
    """Read the note."""
    notes_dir = Path(ctx.obj["notes_dir"])
    note_name = f"{title}.txt"
    if not (notes_dir / note_name).exists():
        print(f"Note with title {repr(title)} does not exist.")
        raise Exit(1)

    with open(notes_dir / note_name, "r") as f:
        note_data = json.load(f)

    print(f"Title: {title}")
    print(f"Tags: {', '.join(note_data['tags'])}")
    print(f"Created at: {note_data['created_at']}")
    print("Content:")
    print(note_data["content"])


@crud_app.command()
def update(
    ctx: Context,
    title: Annotated[str, Argument()],
    content: Annotated[str | None, Option(help="Content of the note")] = None,
    tags: Annotated[
        str | None,
        Option(
            help="Comma separated list of tags",
        ),
    ] = None,
):
    """Update the note."""
    notes_dir = Path(ctx.obj["notes_dir"])
    note_name = f"{title}.txt"
    if not (notes_dir / note_name).exists():
        print(f"Note with title {repr(title)} does not exist.")
        raise Exit(1)

    with open(notes_dir / note_name, "r") as f:
        note_data = json.load(f)
    if content:
        note_data["content"] = content
    if tags:
        note_data["tags"] = tags.split(", ")

    with open(notes_dir / note_name, "w+") as f:
        json.dump(note_data, f)
    print(f"Note {repr(title)} updated.")


@crud_app.command()
def delete(
    ctx: Context,
    title: Annotated[str, Argument()],
):
    """Delete the note."""
    notes_dir = Path(ctx.obj["notes_dir"])
    note_name = f"{title}.txt"
    if not (notes_dir / note_name).exists():
        print(f"Note with title {repr(title)} does not exist.")
        raise Exit(1)

    os.remove(notes_dir / note_name)
    print(f"Note {repr(title)} deleted.")


@crud_app.command()
def show(
    ctx: Context,
    tag: Annotated[str | None, Option(help="Filter notes by tag")] = None,
    keyword: Annotated[str | None, Option(help="Search notes by keyword")] = None,
):
    """Show notes."""
    notes_dir = Path(ctx.obj["notes_dir"])
    notes: list[str] = [note for note in os.listdir(notes_dir) if note.endswith(".txt")]
    results: list[str] = []

    for note in notes:
        with open(notes_dir / note, "r") as f:
            note_data = json.load(f)
        if tag and tag not in note_data["tags"]:
            continue
        if keyword and keyword not in note_data["content"]:
            continue
        results.append(note.replace(".txt", ""))

    print("Notes:")
    if not results:
        print("no notes")
    else:
        for result in results:
            print(f"- {result}")
