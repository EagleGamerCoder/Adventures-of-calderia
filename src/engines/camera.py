"""This script handles the calculation of camera offsets and positioning.

Last updated: v0.0.7a

Classes:
    (Global)
    Camera(tuple[int, int], tuple[int, int]) -> None
        center() -> None  
        update(pygame.Rect) -> None
        set_x(float) -> None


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


class Camera:
    """Controls the visible portion of the game world."""

    def __init__(self, viewport_size: tuple[int, int], map_size: tuple[int, int]) -> None:
        self.viewport_width, self.viewport_height = viewport_size
        self.map_width, self.map_height = map_size

        self.offset = pygame.Vector2(0, 0)

        self.center()


    def center(self) -> None:
        """Centres the camera when the map is smaller than the viewport."""

        # Fall back if the map (x) is smaller than the viewport (x)
        if self.map_width < self.viewport_width:
            self.offset.x = -(self.viewport_width - self.map_width) / 2
        else:
            self.offset.x = 0

        # Fall back if the map (y) is smaller than the viewport (y)
        if self.map_height < self.viewport_height:
            self.offset.y = -(self.viewport_height - self.map_height) / 2
        else:
            self.offset.y = 0


    def update(self, target: pygame.Rect) -> None:
        """Update the camera to follow a target."""

        # Fall back if the map (x) is smaller than the viewport (x)
        if self.map_width < self.viewport_width:
            self.offset.x = -(self.viewport_width - self.map_width) / 2
        else:
            # Calculates the camera's offset (x) to centre the target
            offset_x = target.centerx - (self.viewport_width / 2) 
            # Stop exceeding the map's boundaries by using 'min()' and 'max()'
            self.offset.x = max(0, min(offset_x, self.map_width - self.viewport_width))

        # Fall back if the map (y) is smaller than the viewport (y)
        if self.map_height < self.viewport_height:
            self.offset.y = -(self.viewport_height - self.map_height) / 2
        else:
            # Calculates the camera's offset (y) to centre the target
            offset_y = target.centery - (self.viewport_height / 2)
            # Stop exceeding the map's boundaries by using 'min()' and 'max()'
            self.offset.y = max(0, min(offset_y, self.map_height - self.viewport_height))


    def set_x(self, x: float) -> None:
        """Sets the horizontal camera offset within map boundaries."""

        if self.map_width <= self.viewport_width:
            # Calculates the negative central offset
            self.offset.x = -(self.viewport_width - self.map_width) / 2
            return

        # Stop exceeding the map's boundaries by using 'min()' and 'max()'
        self.offset.x = max(0, min(x, self.map_width - self.viewport_width))