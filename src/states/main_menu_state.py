"""This script stores the main menu state.

Last updated: v0.0.6a

Classes:
    (Global)
    MainMenuState(InputManager, StateManager) -> BaseState
        render(pygame.Surface) -> None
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

from states.base_state import BaseState
from states.state_id import StateID
from managers.input_manager import InputManager
if TYPE_CHECKING:
    from managers.state_manager import StateManager


class MainMenuState(BaseState):
    """Main menu state."""

    def __init__(self, input_manager: InputManager, state_manager: StateManager) -> None:
        super().__init__(input_manager, state_manager)


    def render(self, surface: pygame.Surface) -> None:

        # Left, Top, Width, Height
        rect = pygame.Rect(5, 5, 10, 10)
        
        pygame.draw.rect(
            surface=surface,
            color=(255, 0, 0),
            rect=rect,
            width=1,
        )

    def update(self, delta_time: float) -> None:
        pass