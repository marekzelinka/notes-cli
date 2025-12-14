from typer import Typer

config_app = Typer()


@config_app.callback()
def config():
    """Configuration options."""


@config_app.command()
def create():
    """Create a new configuration."""


@config_app.command()
def show():
    """Show the current configuration."""


@config_app.command()
def update():
    """Setup the notes directory."""
