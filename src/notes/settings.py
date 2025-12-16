import json
from pathlib import Path
from typing import Any

from typer import get_app_dir

APP_NAME = "notes"
APP_VERSION = "0.1.0"
APP_DIR = Path(get_app_dir(APP_NAME))
SETTINGS_PATH = APP_DIR / "config.json"
DEFAULT_NOTES_DIR = APP_DIR / "entries"


def load_settings(settings_path: Path = SETTINGS_PATH):
    if not settings_path.is_file():
        return {"notes_dir": str(DEFAULT_NOTES_DIR)}

    with open(settings_path, "r") as file:
        return json.load(file)


def save_settings(settings: dict[str, Any]):
    if not APP_DIR.exists():
        APP_DIR.mkdir(parents=True, exist_ok=True)

    with open(SETTINGS_PATH, "w") as file:
        json.dump(settings, file, indent=4)
