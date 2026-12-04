"""This script handles the rendering of the main menu animated scene.

Last updated: v0.0.6a

Classes:
    (Global)
    PreviewRenderer(MenuPreview) -> None
        render(pygame.Surface) -> None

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

from ui.menu.menu_preview import MenuPreview
from engines.map_loader import MapLoader
from engines.map_data import MapData

"""

PreviewRenderer 
-> MapData (Global tile IDs) 
-> Tileset Registry (Identifies Tilesets) 
-> Tileset (Calculates the source rectangle, rect)
-> Pygame surface (Individual tile graphics)

"""


class PreviewRenderer:
    """Renders the animated scenery in the main menu."""

    def __init__(self, menu_preview: MenuPreview) -> None:
        self.menu_preview = menu_preview
        self.map_loader = MapLoader()

        self.preview_rect = pygame.Rect(0, 0, 480, 360)
        self.loaded_maps: dict[str, MapData] = {}

        self.load_maps()


    def load_maps(self) -> None:
        """Preloads all available preview maps."""

        # Gathers all of the locations set in `src/ui/menu/menu_preview`
        for location in self.menu_preview.locations:
            name: str = location.location_name
            map_reference: str | None = location.map_reference

            # Skip locations without a map reference
            if map_reference is None:
                continue

            # Get the map data from the tmx file
            loaded_map: MapData = self.map_loader.load(map_reference)

            # Stores the map data 
            self.loaded_maps[name] = loaded_map


    def render(self, surface: pygame.Surface) -> None:
        """Renders the scenery."""

        # Get the location to render
        location = self.menu_preview.current_location
        if location is None:
            return 

        # Retrieve the map to be rendered
        location_map: MapData | None = self.loaded_maps.get(location.location_name)
        if location_map is None:
            return

        