"""This script handles the dataclass to store tileset attributes.

Last updated: v0.0.7a

Classes:
    (Global)
    Tileset() -> dataclass
        get_tile(int) -> pygame.Surface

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

from dataclasses import dataclass, field
from pathlib import Path
import pygame


@dataclass(frozen=True, slots=True)
class Tileset:
    """All tileset attributes."""

    name: str
    first_gid: int
    tile_width: int
    tile_height: int
    tile_count: int
    columns: int
    image_width: int
    image_height: int
    image_path: Path

    # Encapsulating the Pygame Image to the dataclass
    image: pygame.Surface = field(
        init = False,
        repr = False,
        compare = False
    )

    def __post_init__(self) -> None:
        """Load the tileset image."""

        # Load the image using the set image Path via pygame
        # '.convert_alpha()' prepares the image for efficient rendering while preserving 
        # its transparency
        loaded_image: pygame.Surface = pygame.image.load(str(self.image_path)).convert_alpha()

        # Sets the image in the dataclass to the loaded image, bypassing 'frozen=True'
        object.__setattr__(self, "image", loaded_image)

    def get_tile(self, tile_id: int) -> pygame.Surface:
        """Finds a tile surface based upon the tile id provided."""

        # The tile_id must fit in the range of values
        if not (0 <= tile_id <= self.tile_count - 1):
            raise ValueError(f"tile_id: {tile_id}, must be a valid number from 0 to tile_count-1.")

        # Remainder of the id divided by the number of columns
        column = tile_id % self.columns

        # Division of the id divided by the number of columns
        row = tile_id // self.columns

        # Calculate pixel coords
        x, y = column * self.tile_width, row * self.tile_height 

        # Make the rect from these 
        rect = pygame.Rect(x, y, self.tile_width, self.tile_height)

        # Returns a new surface representing the selected portion of the original image
        return self.image.subsurface(rect)