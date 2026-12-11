"""This script handles the creation of the menu atmospheric fade.

Last updated: v0.0.7a

Classes:
    (Global)
    MenuBackground(tuple[int, int], MenuBackgroundConfig) -> None
        create_gradient() -> None
        render(pygame.Surface, tuple[int, int]) -> None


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

from core.config import MenuBackgroundConfig

class MenuBackground:
    """Renders the atmospheric main menu background."""

    def __init__(self, size: tuple[int, int], config: MenuBackgroundConfig) -> None:
        self.config = config
        
        # Size of the fade elemment only (Not the whole screen)
        self.width, self.height = size
        self.strip_width = self.config.strip_width

        # SRCALPHA gives this surface an alpha channel, allowing us to control its transparency
        self.gradient_surface = pygame.Surface(size, pygame.SRCALPHA)

        # Starting opacity from left to right
        self.max_opacity: float = self.config.max_opacity

        # Initialise the gradient
        if self.config.gradient_enabled:
            self.create_gradient()


    def create_gradient(self) -> None:
        """Creates the gradient for the back of the menu."""
        
        # Clears the gradient surface to trnasparent black
        self.gradient_surface.fill((0, 0, 0, 0))

        # Calculate the number of vertical strips required (Ceiling div)
        strip_count = (self.width + self.strip_width - 1) // self.strip_width

        # Loop through every strip 
        for strip in range(strip_count):

            # Calculate the opacity 
            opacity = self.max_opacity if strip_count == 1 else self.max_opacity * (strip / (strip_count - 1))

            # Calculate the x value for the rect to be drawn at 
            rect_pos_x = strip * self.strip_width

            # Calculate the strip's width so that it isn't drawn over the borders of the surface
            strip_width_ = min(self.strip_width, self.width - rect_pos_x)

            # Create the rect for the given step
            rect = pygame.Rect(rect_pos_x, 0, strip_width_, self.height)

            # Draw the strip's rect
            pygame.draw.rect(
                surface=self.gradient_surface, 
                color=(0, 0, 0, int(opacity)),
                rect=rect
            )


    def render(self, surface: pygame.Surface, position: tuple[int, int]) -> None:
        """Renders the background gradient onto the given surface."""

        if self.config.gradient_enabled:
            surface.blit(self.gradient_surface, position)