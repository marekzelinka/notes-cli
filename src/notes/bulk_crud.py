import glob
import os
import re
from enum import StrEnum, auto
from pathlib import Path
from typing import Annotated, Callable

from typer import Argument, Context, Typer

app = Typer()


@app.callback()
def bulk_crud():
    """Bulk operations on notes."""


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


def camelcase(string: str):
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
):
    """Rename notes to a naming convention."""
    notes_dir = Path(ctx.obj["notes_dir"])

    path = os.path.join(notes_dir, from_pattern)
    files = glob.glob(path)

    print(files)
    for file_path in files:
        file_name = Path(file_path).stem
        note_name = f"{file_name}.txt"

        transform = NAMING_CONVENTIONS[naming_convention]
        new_name = transform(file_name) + ".txt"

        os.rename(notes_dir / note_name, notes_dir / new_name)
        print(f"Note {repr(file_name + '.txt')} renamed to {repr(new_name)}.")
