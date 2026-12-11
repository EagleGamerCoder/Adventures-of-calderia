"""This script stores the main menu state.

Last updated: v0.0.7a

Classes:
    (Global)
    MainMenuState(InputManager, StateManager, MenuConfig) -> BaseState
        render(pygame.Surface) -> None
        render_ui(pygame.Surface, float, tuple[int, int]) -> None
        update(float) -> None  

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
from typing import TYPE_CHECKING

import pygame

from core.config import MenuConfig
from states.base_state import BaseState
from managers.input_manager import InputManager
from ui.menu.menu_preview import MenuPreview
from ui.menu.preview_renderer import PreviewRenderer
from ui.menu.menu_background import MenuBackground
from ui.menu.menu_ui import MenuUI
if TYPE_CHECKING:
    from managers.state_manager import StateManager


class MainMenuState(BaseState):
    """Main menu state."""

    def __init__(self, input_manager: InputManager, state_manager: StateManager, menu_config: MenuConfig) -> None:
        super().__init__(input_manager, state_manager)
        self.menu_config = menu_config

        # Preview rendering
        self.menu_preview = MenuPreview(
            config=self.menu_config.preview
        )
        self.preview_renderer = PreviewRenderer(
            menu_preview=self.menu_preview
        )

        # Gradient background
        # Size it to fit the right-hand area of the screen by the config
        self.menu_background = MenuBackground(
            size=(int(self.preview_renderer.preview_rect.width * self.menu_config.background.gradient_width), self.preview_renderer.preview_rect.height),
            config=self.menu_config.background,
        )
        self.menu_background_position=(int(self.preview_renderer.preview_rect.width * self.menu_config.layout.preview_width), 0)

        # Menu Buttons and UI
        self.menu_ui = MenuUI(
            config_button=self.menu_config.buttons, 
            config_title=self.menu_config.title,
            input_manager=self.input_manager,
            menu_rect=pygame.Rect(self.preview_renderer.preview_rect.width * self.menu_config.layout.preview_width, 0, self.preview_renderer.preview_rect.width * self.menu_config.layout.menu_width, self.preview_renderer.preview_rect.height),
        )

    def render(self, surface: pygame.Surface) -> None:

        # Render the game preview
        self.preview_renderer.render(surface=surface)

        # UI Background Rendering
        self.menu_background.render(surface=surface, position=self.menu_background_position)


    def render_ui(self, surface: pygame.Surface, scale_factor: float, offset: tuple[int, int]) -> None:

        # Main UI Rendering
        self.menu_ui.render(surface=surface, scale_factor=scale_factor, offset=offset)

    def update(self, delta_time: float) -> None:

        # Forward the update call to the game preview
        self.menu_preview.update(delta_time=delta_time)

        # Handle menu interactions
        self.menu_ui.handle_events()

        # Forward the update call to the menu ui
        self.menu_ui.update(delta_time=delta_time)