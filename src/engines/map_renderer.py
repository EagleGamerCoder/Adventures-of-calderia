"""This script handles the rendering of maps.

Last updated: v0.0.7a

Classes:
    (Global)
    MapRenderer(MapData) -> None
        get_tileset_for_gid(int) -> tuple[Tileset, int] | None
        render_layer(pygame.Surface, MapLayer, pygame.Vector2) -> None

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

from engines.tileset import Tileset
from engines.map_data import MapData
from engines.map_layer import MapLayer


class MapRenderer:
    """Renders map data onto a Pygame surface."""

    def __init__(self, map_data: MapData) -> None:
        self.map_data = map_data

    def get_tileset_for_gid(self, global_gid: int) -> tuple[Tileset, int] | None:
        """Finds a tileset and a local id based upon the global id."""

        # Check if the id is 0 - Empty tile so dont render
        if global_gid == 0:
            return None

        # Loop through each tile set 
        for tileset in self.map_data.tilesets:

            # Check the tileset's GID range and if the global id is within it
            if tileset.first_gid <= global_gid < tileset.first_gid + tileset.tile_count:

                # Return the tileset and the local id
                return tileset, global_gid - tileset.first_gid

        # If not found then return None as it doesnt exist
        return None

    def render_layer(self, surface: pygame.Surface, layer: MapLayer, camera_offset: pygame.Vector2) -> None:
        """Renders one specific map layer onto the supplied surface."""

        # Get the tile grid from the mapdata
        tile_grid = self.map_data.layers.get(layer)
        if tile_grid is None:
            return

        # Loop through the rows and then the columns
        for row_index, row in enumerate(tile_grid):
            for column_index, global_gid in enumerate(row):

                # Find the tilset
                tileset_data = self.get_tileset_for_gid(global_gid)
                if tileset_data is None:
                    continue

                # Extract the individual pieces of data
                tileset, local_id = tileset_data

                # Calculate the world coords
                world_coord_x, world_coord_y = column_index * tileset.tile_width, row_index * tileset.tile_height

                # Convert the world coords into the camera destination coords via the 
                # calculated camera offset
                destination = (round(world_coord_x - camera_offset.x), round(world_coord_y - camera_offset.y))

                # Blit the image onto the surface at the specified destination 
                surface.blit(tileset.get_tile(local_id), destination)