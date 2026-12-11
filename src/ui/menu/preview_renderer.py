"""This script handles the rendering of the main menu animated scene.

Last updated: v0.0.7a

Classes:
    (Global)
    PreviewRenderer(MenuPreview) -> None
        (Local)
        _load_maps() -> None
        (Global)
        render(pygame.Surface) -> None
        render_fade(pygame.Surface) -> None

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
from engines.camera import Camera
from engines.map_renderer import MapRenderer
from engines.world_renderer import WorldRenderer

"""

PreviewRenderer 
-> MapData (Global tile IDs) 
-> Tileset Registry (Identifies Tilesets) 
-> Tileset (Calculates the source rectangle, rect)
-> Pygame surface (Individual tile graphics)

MenuPreview
|
>
PreviewRenderer
|
>
WorldRenderer
> MapRenderer
> Camera

"""


class PreviewRenderer:
    """Renders the animated scenery in the main menu."""

    def __init__(self, menu_preview: MenuPreview) -> None:
        self.menu_preview = menu_preview
        self.map_loader = MapLoader()

        self.preview_rect = pygame.Rect(0, 0, 480, 360)

        # SRCALPHA gives this surface an alpha channel, allowing us to control its transparency
        self.fade_surface = pygame.Surface(self.preview_rect.size, pygame.SRCALPHA)

        # Store the world renderers to store the individual world attributes
        self.world_renderers: dict[str, WorldRenderer] = {}

        self._load_maps()


    def _load_maps(self) -> None:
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

            # Create the map renderer and extract the dimensions from the data
            map_renderer = MapRenderer(loaded_map)
            map_size = (loaded_map.width * loaded_map.tile_width, loaded_map.height * loaded_map.tile_height)

            # Create a camera to control the viewport of the player
            cam = Camera(self.preview_rect.size, map_size)

            # Create a world renderer and store it
            world_renderer = WorldRenderer(map_renderer, cam)
            self.world_renderers[name] = world_renderer


    def render(self, surface: pygame.Surface) -> None:
        """Renders the scenery."""

        # Get the location to render
        location = self.menu_preview.current_location
        if location is None:
            return 

        # Retrieve the world map to be rendered
        world_renderer = self.world_renderers.get(location.location_name)
        if world_renderer is None:
            return

        # Pass the calculated x into the camera to pan it
        world_renderer.camera.set_x(self.menu_preview.camera_x)

        # Render the world without a target as this is for the menu not the 
        # main overworld
        world_renderer.render(surface=surface, viewport=self.preview_rect)

        # Render the fade
        self.render_fade(surface=surface)


    def render_fade(self, surface: pygame.Surface) -> None:
        """Renders the transition fade over the scenery."""

        # Get the current fade transition opacity
        opacity = self.menu_preview.transition_opacity

        # SRCALPHA allows for the fourth colour value (transparency)
        self.fade_surface.fill((0, 0, 0, int(opacity)))

        # Draw the fade over the preview area
        surface.blit(self.fade_surface, self.preview_rect)