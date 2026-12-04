"""This script manages the pygame window as an OOP object.

Last updated: v0.0.6a

Classes:
    (Global)
    Window('WindowConfig') -> None 
        (Local)
        _initialise() -> pygame.Surface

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

from core.config import WindowConfig


class Window:
    """Manages the game's window."""

    def __init__(self, window_config: WindowConfig) -> None:
        self.window_config = window_config

        self.height = window_config.height
        self.width = window_config.width
        # Flags
        self.fullscreen = window_config.fullscreen
        self.scaled = window_config.scaled
        self.resizable = window_config.resizable

        self.window = self._initialise()


    def _initialise(self) -> pygame.Surface:
        """Creates the primary window surface."""
        # Formats the size into a point of screen coordinates
        _size = (self.width, self.height)

        # Adds the flag components of the window via the '|' operator
        _flags = 0
        # Fullscreen or not
        if self.fullscreen == True:
            _flags |= pygame.FULLSCREEN
        # Scales up smaller windows to fit the graphics of a higher 
        # resolution screen to make it have sharper graphics.
        if self.scaled == True:
            _flags |= pygame.SCALED
        # Allows for window resizing for better UX
        if self.resizable == True:
            _flags |= pygame.RESIZABLE

        # Create the surface
        surface = pygame.display.set_mode(
            # Size of the windowed screen
            size = _size,
            # Components
            flags = _flags,
        )
        # Set window name/caption
        pygame.display.set_caption("Adventures of Calderia")

        return surface