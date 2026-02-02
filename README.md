# Notes CLI

A simple, but effective Notes CLI, that allows user to take notes on the go.

## Features

- crud notes
- bulk updates, like renaming and deleting
- config managment

## Usage

```sh
$ notes [OPTIONS] COMMAND [ARGS]...
# or
$ n [OPTIONS] COMMAND [ARGS]...
```

**Options**:

- `--install-completion`: Install completion for the current shell.
- `--show-completion`: Show completion for the current shell, to copy it or customize the installation.
- `--help`: Show this message and exit.

**Commands**:

- `create`: Create a new note.
- `read`: Read the note.
- `update`: Update the note.
- `delete`: Delete the note.
- `show`: Show notes.
- `bulk`: Bulk operations on notes.
- `config`: Configuration options.

## Setup

This project uses the modern `pyproject.toml` standard for dependency management and requires the `uv` tool to manage the environment.

1.  **Ensure `uv` is installed** globally on your system. If not, follow the official installation guide for [`uv`](https://docs.astral.sh/uv/).

2.  **Install application as tool**

    ```sh
    uv tool install . -e
    ```

3.  **Run tool globally**

    ```sh
    notes show
    # also available as `n show`
    ```

## Tech Stack

- **Python** to write the program.
- **UV** for project managment.
- **typer** for building CLI applications.
