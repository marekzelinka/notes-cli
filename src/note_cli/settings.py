import json
from pathlib import Path
from typing import Final, TypedDict

from typer import get_app_dir

APP_NAME: Final[str] = "notes"
APP_VERSION: Final[str] = "0.1.0"
APP_DIR: Final[Path] = Path(get_app_dir(APP_NAME))
SETTINGS_PATH: Final[Path] = APP_DIR / "config.json"
DEFAULT_NOTES_DIR: Final[Path] = APP_DIR / "entries"


class Settings(TypedDict):
    notes_dir: str


def load_settings(settings_path: Path = SETTINGS_PATH) -> Settings:
    if not settings_path.is_file():
        return {"notes_dir": str(DEFAULT_NOTES_DIR)}

    with open(settings_path) as file:
        return json.load(file)


def save_settings(settings: Settings) -> None:
    if not APP_DIR.exists():
        APP_DIR.mkdir(parents=True, exist_ok=True)

    with open(SETTINGS_PATH, "w") as file:
        json.dump(settings, file, indent=4)
