from typer import Typer

app = Typer()


@app.command()
def create():
    """Create a new note."""


@app.command()
def read():
    """Read the note."""


@app.command()
def update():
    """Update the note."""


@app.command()
def delete():
    """Delete the note."""


@app.command()
def show():
    """Show notes."""
