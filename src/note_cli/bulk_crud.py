import glob
import os
import re
from collections.abc import Callable
from enum import StrEnum, auto
from pathlib import Path
from typing import Annotated

from typer import Argument, Context, Typer

app = Typer()


@app.callback()
def bulk_crud() -> None:
    """Bulk operations on notes."""


@app.command()
def delete(
    ctx: Context,
    pattern: Annotated[str, Argument()],
) -> None:
    """Delete notes that follows a pattern."""
    notes_dir = ctx.obj["notes_directory"]
    files = glob.glob(pattern)

    for file_path in files:
        title = Path(file_path).stem
        note_name = f"{title}.txt"
        if not (notes_dir / note_name).exists():
            print(f"Note with title {title!r} does not exist. Skipping.")
            continue

        (notes_dir / note_name).unlink()

        print(f"Note {title!r} deleted.")


def snakecase(string: str) -> str:
    string = re.sub(r"(?<!^)(?=[A-Z])", "_", string)
    string = string.replace("-", "_")
    string = string.replace(" ", "_")

    return string.lower()


def kebabcase(string: str) -> str:
    string = re.sub(r"(?<!^)(?=[A-Z])", "-", string)
    string = string.replace("_", "-")
    string = string.replace(" ", "-")
    return string.lower()


def camelcase(string: str) -> str:
    words = re.split("_|-", string)
    return words[0].lower() + "".join(word.title() for word in words[1:])


class NamingConventions(StrEnum):
    SNAKECASE = auto()
    KEBABCASE = auto()
    CAMELCASE = auto()


NAMING_CONVENTIONS: dict[NamingConventions, Callable[[str], str]] = {
    NamingConventions.SNAKECASE: snakecase,
    NamingConventions.KEBABCASE: kebabcase,
    NamingConventions.CAMELCASE: camelcase,
}


@app.command()
def rename(
    ctx: Context,
    from_pattern: Annotated[str, Argument()],
    naming_convention: Annotated[
        NamingConventions, Argument()
    ] = NamingConventions.SNAKECASE,
) -> None:
    """Rename notes to a naming convention."""
    notes_dir = Path(ctx.obj["notes_dir"])

    path = os.path.join(notes_dir, from_pattern)
    files = glob.glob(path)

    print(files)

    for file_path in files:
        title = Path(file_path).stem
        note_name = f"{title}.txt"

        transform = NAMING_CONVENTIONS[naming_convention]
        new_name = transform(title) + ".txt"

        os.rename(notes_dir / note_name, notes_dir / new_name)

        print(f"Note {title + '.txt'!r} renamed to {new_name!r}.")
