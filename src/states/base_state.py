"""This script stores the base state.

Last updated: v0.0.7a

Classes:
    (Global)
    BaseState(InputManager, StateManager) -> None
        enter() -> None
        exit() -> None
        update(float) -> None
        render(pygame.Surface) -> None
        render_ui(pygame.Surface, float, tuple[int, int]) -> None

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

from managers.input_manager import InputManager
if TYPE_CHECKING:
    from managers.state_manager import StateManager    


class BaseState:
    """The base state for other state classes to inherit from."""

    def __init__(self, input_manager: InputManager, state_manager: StateManager) -> None:
        """Base attributes for the states."""
        self.input_manager = input_manager
        self.state_manager = state_manager

    def enter(self) -> None:
        """Runs when the state becomes active."""

    def exit(self) -> None:
        """Runs when the state becomes inactive."""

    def update(self, delta_time: float) -> None:
        """Updates the state and it's logic.
        
        delta_time: Time passed (elapsed) since the last update.
        """

    def render(self, surface: pygame.Surface) -> None:
        """Renders (draws) the state.
        
        surface: Pygame surface to render onto, rather than independantly using 'Window'.
        """

    def render_ui(self, surface: pygame.Surface, scale_factor: float, offset: tuple[int, int]) -> None:
        """Renders UI Elements directly onto the display surface, without nearest-neighbour scaling.
        
        surface: Pygame surface to render onto, rather than independantly using 'Window'.
        scale_factor: Factor used to enlarge the virtual game surface.
        offset: Position where the scaled game surface begins.
        """