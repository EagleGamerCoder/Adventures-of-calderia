"""This script coordinates the world rendering sequence.

Last updated: v0.0.7a

Classes:
    (Global)
    WorldRenderer(MapRenderer, Camera) -> None
        render(pygame.Surface, pygame.Rect | None, pygame.Rect | None = None) -> None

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

from engines.camera import Camera
from engines.map_renderer import MapRenderer
from engines.map_layer import MapLayer


class WorldRenderer:
    """Coordinates rendering of the game world."""

    def __init__(self, map_renderer: MapRenderer, camera: Camera) -> None:
        self.map_renderer = map_renderer
        self.camera = camera

    def render(self, surface: pygame.Surface, target: pygame.Rect | None = None, viewport: pygame.Rect | None = None) -> None:
        """Render the world and its map layers.
        
        target: controls what the camera follows
        viewport: controls where the world is allowed to draw
        """

        # Forward the camera update call
        if target is not None:
            self.camera.update(target=target)

        previous_clip = surface.get_clip()

        try:
            # Apply viewport clipping if one was supplied
            if viewport is not None:
                surface.set_clip(viewport)
            
            # Update each map layer
            self.map_renderer.render_layer(
                surface=surface,
                layer=MapLayer.GROUND,
                camera_offset=self.camera.offset
            )
            self.map_renderer.render_layer(
                surface=surface,
                layer=MapLayer.ENVIRONMENT,
                camera_offset=self.camera.offset
            )
            self.map_renderer.render_layer(
                surface=surface,
                layer=MapLayer.FOREGROUND,
                camera_offset=self.camera.offset
            )

        finally:
            # Restore the previous clipping
            surface.set_clip(previous_clip)