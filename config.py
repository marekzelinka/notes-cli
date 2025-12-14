import json
from pathlib import Path
from typing import Any

from typer import get_app_dir

VERSION = "0.1.0"
APP_NAME = "my-notes-cli"

APP_DIR = Path(get_app_dir(APP_NAME))
CONFIG_PATH = APP_DIR / "config.json"
DEFAULT_NOTES_DIR = APP_DIR / "notes"


def load_config(config_path: Path = CONFIG_PATH):
    if not config_path.is_file():
        return {"notes_dir": str(DEFAULT_NOTES_DIR)}

    with open(config_path, "r") as file:
        return json.load(file)


def save_config(config: dict[str, Any]):
    if not APP_DIR.exists():
        APP_DIR.mkdir(parents=True, exist_ok=True)
        # (APP_DIR / "notes").mkdir(parents=True, exist_ok=True)

    with open(CONFIG_PATH, "w") as file:
        json.dump(config, file, indent=4)
