"""This script renders the current state.

Last updated: v0.0.3a

Classes:
    (Global)
    RenderingManager('StateManager') -> None
        clear() -> None
        render() -> None
        present() -> None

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

import pygame

from managers.state_manager import StateManager
from engines.window import Window


class RenderingManager:
    """Renders the currently active state."""


    def __init__(self, state_manager: StateManager, window: Window) -> None:
        self.state_manager = state_manager
        self.window = window


    def clear(self) -> None:
        """Clears the previous frame.""" 

        # (20, 20, 20) to temporarily see against a fully black screen
        self.window.window.fill((20, 20, 20))


    def render(self) -> None:
        """Requests the active state to draw itself."""

        # Renders the state via the StateManager
        self.state_manager.render(self.window.window)


    def present(self) -> None:
        """Displays the completed game frame."""

        # Displays the completed frame using pygame
        pygame.display.flip()