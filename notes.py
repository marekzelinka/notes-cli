from typer import Typer

notes_app = Typer()


@notes_app.command()
def create():
    """Create a new note."""


@notes_app.command()
def read():
    """Read the note."""


@notes_app.command()
def update():
    """Update the note."""


@notes_app.command()
def delete():
    """Delete the note."""


@notes_app.command()
def show():
    """Show notes."""
