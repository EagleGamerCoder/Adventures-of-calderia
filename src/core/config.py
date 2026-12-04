"""This script manages the game's configuration aspects via the base config and dataclasses.

Last updated: v0.0.6a

Functions:
    (Local)
    _read_json(Path) -> dict
    (Global)
    construct_config(Path?) -> 'GameConfig' | None

Classes:
    (Global)
    WindowConfig() -> dataclass 
    GameConfig() -> dataclass

~~~~~~~~~~
Copyright 2026 EagleGamerCoder

Permission is hereby granted, free of charge, to any person obtaining a copy of this 
software and associated documentation files (the “Software”), to deal in the 
Software without restriction, including without limitation the rights to use, copy, 
modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, 
and to permit persons to whom the Software is furnished to do so, subject to the 
following conditions:

The above copyright notice and this permission notice shall be included in all copies 
or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, 
INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A 
PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT 
HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF 
CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE 
OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
~~~~~~~~~~

"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import json

# - PurePath
# Finds the path for the current file 
FILE_PATH = Path(__file__)
# Finds the path to the root of the project by 
# 3 parents and resolving any symlinks
ROOT_PATH = FILE_PATH.resolve().parent.parent.parent.resolve()
# Find the path of the base config file via operators
BASE_CONFIG_FILE_PATH = ROOT_PATH / 'config' / 'base_config.json'


@dataclass(frozen=True, slots=True)
class WindowConfig:
    """Window Configuration aspects."""

    # Dimensions 
    width: int
    height: int
    fullscreen: bool
    scaled: bool
    resizable: bool


@dataclass(frozen=True, slots=True)
class GameConfig:
    """All Configuration aspects."""

    # Window 
    window: WindowConfig

    # FPS
    target_fps: int


def _read_json(file_path: Path) -> dict | None:
    """Reads a json file under a path and returns the data as a dictionary."""
    with open(file=file_path, mode="r", encoding="utf-8") as f:
        return json.load(f) or None


def construct_config(base_config_file_path: Path = BASE_CONFIG_FILE_PATH) -> GameConfig:
    """Constructs a game configuration object based upon the file path given."""

    if not (base_config_file_path.exists()):
        raise FileNotFoundError(f"Config file not found at path: {base_config_file_path}.")

    # Attempts to gather data from the file path
    data = _read_json(base_config_file_path)
    if data is None or data == {}:
        raise ValueError(f"No data found at path: {base_config_file_path}.")

    # Returns a formatted data class of the configuration
    return GameConfig(
        window = WindowConfig(
            width = data['window']['width'],
            height = data['window']['height'],
            fullscreen = data['window']['fullscreen'],
            scaled = data['window']['scaled'],
            resizable = data['window']['resizable'],
        ),
        target_fps=data['game']['target_fps']
    )