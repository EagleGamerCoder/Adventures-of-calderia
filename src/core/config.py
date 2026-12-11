"""This script manages the game's configuration aspects via the base config and dataclasses.

Last updated: v0.0.7a

Functions:
    (Local)
    _read_json(Path) -> dict
    (Global)
    construct_config(Path?) -> 'GameConfig' | None

Classes:
    (Global)
    WindowConfig() -> dataclass 
    MenuLayoutConfig() -> dataclass 
    MenuBackgroundConfig() -> dataclass 
    MenuPreviewConfig() -> dataclass 
    MenuButtonConfig() -> dataclass 
    MenuTitleConfig() -> dataclass
    MenuConfig() -> dataclass 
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
# Find the path of the config files via operators
BASE_CONFIG_FILE_PATH = ROOT_PATH / 'config' / 'base_config.json'
MENU_CONFIG_FILE_PATH = ROOT_PATH / 'config' / 'menu_config.json'


"""
CONFIG STRUCTURE (LU: 0.0.7a):

GameConfig
> WindowConfig
> target_fps
> MenuConfig
-----> MenuLayoutConfig
-----> MenuBackgroundConfig
-----> MenuPreviewConfig
-----> MenuButtonConfig

"""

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
class MenuLayoutConfig:
    """Stores the proportions of the main menu layout."""

    preview_width: float
    menu_width: float


@dataclass(frozen=True, slots=True)
class MenuBackgroundConfig:
    """Stores the menu background and gradient settings."""

    gradient_enabled: bool
    gradient_width: float
    strip_width: int
    max_opacity: float


@dataclass(frozen=True, slots=True)
class MenuPreviewConfig:
    """Stores the menu world preview settings."""

    pan_duration: float
    camera_speed: float
    transition_duration: float


@dataclass(frozen=True, slots=True)
class MenuButtonConfig:
    """Stores the menu button dimensions and contents."""

    width: int
    height: int
    spacing: int
    font_size: int
    items: tuple[str, ...]
    selected_colour: tuple[int, int, int]
    base_colour: tuple[int, int, int]
    disabled_colour: tuple[int, int, int]


@dataclass(frozen=True, slots=True)
class MenuTitleConfig:
    """Stores all title values and contents."""
    
    subtitle: str
    title: str
    subtitle_font_size: int
    title_font_size: int
    subtitle_colour: tuple[int, int, int]
    title_colour: tuple[int, int, int]
    vertical_position: float
    line_spacing: int
    button_gap: int

@dataclass(frozen=True, slots=True)
class MenuConfig:
    """Stores all main menu configuration settings."""

    layout: MenuLayoutConfig
    background: MenuBackgroundConfig
    preview: MenuPreviewConfig
    buttons: MenuButtonConfig
    title: MenuTitleConfig


@dataclass(frozen=True, slots=True)
class GameConfig:
    """All Configuration aspects."""

    window: WindowConfig
    target_fps: int
    menu: MenuConfig


def _read_json(file_path: Path) -> dict | None:
    """Reads a json file under a path and returns the data as a dictionary."""
    with open(file=file_path, mode="r", encoding="utf-8") as f:
        return json.load(f) or None


def construct_config() -> GameConfig:
    """Constructs a game configuration object based upon the file path given."""

    # Existance checks
    if not (BASE_CONFIG_FILE_PATH.exists()):
        raise FileNotFoundError(f"Config file not found at path: {BASE_CONFIG_FILE_PATH}.")
    if not (MENU_CONFIG_FILE_PATH.exists()):
        raise FileNotFoundError(f"Config file not found at path: {MENU_CONFIG_FILE_PATH}.")

    # Attempts to gather data from the file paths
    base_data = _read_json(BASE_CONFIG_FILE_PATH)
    if base_data is None or base_data == {}:
        raise ValueError(f"No data found at path: {BASE_CONFIG_FILE_PATH}.")
    menu_data = _read_json(MENU_CONFIG_FILE_PATH)
    if menu_data is None or menu_data == {}:
        raise ValueError(f"No data found at path: {MENU_CONFIG_FILE_PATH}.")

    # Returns a formatted data class of the configuration
    return GameConfig(
        window = WindowConfig(
            width = base_data['window']['width'],
            height = base_data['window']['height'],
            fullscreen = base_data['window']['fullscreen'],
            scaled = base_data['window']['scaled'],
            resizable = base_data['window']['resizable'],
        ),

        target_fps=base_data['game']['target_fps'],

        menu = MenuConfig(
            layout = MenuLayoutConfig(
                preview_width = menu_data['layout']['preview_width'],
                menu_width = menu_data['layout']['menu_width'],
            ),
            background = MenuBackgroundConfig(
                gradient_enabled = menu_data['background']['gradient_enabled'],
                gradient_width = menu_data['background']['gradient_width'],
                strip_width = menu_data['background']['strip_width'],
                max_opacity = menu_data['background']['max_opacity'],
            ),
            preview = MenuPreviewConfig(
                pan_duration = menu_data['preview']['pan_duration'],
                camera_speed = menu_data['preview']['camera_speed'],
                transition_duration = menu_data['preview']['transition_duration'],
            ),
            buttons = MenuButtonConfig(
                width = menu_data['buttons']['width'],
                height = menu_data['buttons']['height'],
                spacing = menu_data['buttons']['spacing'],
                font_size = menu_data['buttons']['font_size'],
                items = tuple(menu_data['buttons']['items']),
                selected_colour = tuple(menu_data['buttons']['selected_colour']),
                base_colour = tuple(menu_data['buttons']['base_colour']),
                disabled_colour = tuple(menu_data['buttons']['disabled_colour']),
            ),
            title = MenuTitleConfig(
                subtitle = menu_data['title']['subtitle'],
                title = menu_data['title']['title'],
                subtitle_font_size = menu_data['title']['subtitle_font_size'],
                title_font_size = menu_data['title']['title_font_size'],
                subtitle_colour = menu_data['title']['subtitle_colour'],
                title_colour = menu_data['title']['title_colour'],
                vertical_position = menu_data['title']['vertical_position'],
                line_spacing = menu_data['title']['line_spacing'],
                button_gap = menu_data['title']['button_gap'],
            )
        )
    )