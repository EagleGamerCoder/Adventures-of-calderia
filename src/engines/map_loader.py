"""This script loads .tmx files and creates organised classes from the data.

Last updated: v0.0.7a

Classes:
    (Global)
    MapLoader() -> None
        load(str) -> MapData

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

# Element tree to handle the .tmx files
import xml.etree.ElementTree as ET
from pathlib import Path

from engines.map_data import MapData
from engines.tileset import Tileset
from engines.map_layer import MapLayer


class MapLoader:
    """Loads map data from .TMX files."""

    """Sample TMX file:
    
    <map width="40" height="25" tilewidth="32" tileheight="32">
        <layer name="Ground" width="40" height="25">
            <data encoding="csv">
                1,1,1,2,2,2
            </data>
            ...
        </layer>
        ...
    </map>

    ------------------------------

    
    `tree = ET.parse("example.tmx")`
    ^ Reads the TMX (XML) file 
    `root = tree.getroot()`
    ^ Retrieves the document's root element
    `layers = root.findall("layer")`
    ^ Retrieves the layers

    """

    def __init__(self) -> None:
        # Registry to convert the strings in the layer names to the MapLayer values
        self.layer_registry: dict[str, MapLayer] = {
            "Ground": MapLayer.GROUND,
            "Environment": MapLayer.ENVIRONMENT,
            "Foreground": MapLayer.FOREGROUND,
        }


    def load(self, file_path: str) -> MapData:
        """Loads a .TMX file and returns its map data."""

        # Turns the string file path into a usable Absolute Path of 
        # the TMX file
        map_path = Path(file_path).resolve()

        # Reads the TMX file and creates a element tree
        tree = ET.parse(map_path)

        # Gets the root element to access its properties
        root = tree.getroot()

        # Get the dimensions of the file
        width, height = root.get("width"), root.get("height")
        tile_width, tile_height = root.get("tilewidth"), root.get("tileheight")

        # Fail gracefully if the dimensions do not exist
        if width is None or height is None or tile_width is None or tile_height is None:
            raise ValueError(".TMX map is missing its dimensions.")

        # Convert to integers to fit the MapData format
        map_width, map_height = int(width), int(height)
        tile_width, tile_height = int(tile_width), int(tile_height)

        # Set a dictionary to store the grids for different layers
        loaded_tile_grids: dict[MapLayer, list[list[int]]] = {}

        # Set a list for the different tilesets
        loaded_tile_sets: list[Tileset] = []

        # Retrieve all the tilesets in the TMX file
        tile_sets = root.findall("tileset")

        # Iterate through the tilesets
        for tile_set in tile_sets:
            # Gets the Global Tile IDs for each tile set
            # (0: Empty tile, 1: Grass)
            first_gid = tile_set.get("firstgid")
            if first_gid is None:
                continue
            else: 
                # Convert to a integer
                first_gid = int(first_gid)

            # Gets the source of each tile set 
            # (The .tsx file for the tileset)
            source = tile_set.get("source")
            if source is None:
                continue

            # Finds the path of the tile set 
            # E.g. maps -> assets -> source (tilesets/Grass.txt)
            tile_set_path = (map_path.parent / source).resolve()

            # Parse the .tsx file to read it and get the root <tileset> 
            # element. This allows access to the metadata (<tileset name="Grass" 
            # tilewidth="32" tileheight="32" tilecount="1" columns="1">)
            tile_set_tree = ET.parse(tile_set_path)
            tile_set_root = tile_set_tree.getroot() 

            tile_set_attributes = {
                "name": tile_set_root.get("name"),
                "tile_width": int(tile_set_root.get("tilewidth") or 0),
                "tile_height": int(tile_set_root.get("tileheight") or 0),
                "tile_count": int(tile_set_root.get("tilecount") or 0),
                "columns": int(tile_set_root.get("columns") or 0),
            }

            # Pass to new tileset is the name is invalid
            if tile_set_attributes["name"] is None:
                continue

            # Retrieve the image child element
            image_element = tile_set_root.find("image")
            if image_element is None:
                continue

            # Resolve the source path in coordination with the image
            image_source = image_element.get("source")
            if image_source is None:
                continue
            image_path = (tile_set_path.parent / image_source).resolve()
            
            image_attributes = {
                "img_path": image_path,
                "img_width": int(image_element.get("width") or 0),
                "img_height": int(image_element.get("height") or 0),
            }

            # Tileset object creation using the gathered attributes
            loaded_tileset = Tileset(
                name = tile_set_attributes["name"],
                first_gid = first_gid,
                tile_width = tile_set_attributes["tile_width"],
                tile_height = tile_set_attributes["tile_height"],
                tile_count = tile_set_attributes["tile_count"],
                columns = tile_set_attributes["columns"],
                image_width = image_attributes["img_width"],
                image_height = image_attributes["img_height"],
                image_path = image_attributes["img_path"],
            )

            # Add the loaded tileset obj to the list of tilesets
            loaded_tile_sets.append(loaded_tileset)

        # Retrieve all the layers in the TMX file
        layers = root.findall("layer")

        # Iterate through each layer
        for layer in layers:
            # "name" represents the value found in '<layer name="LAYER_NAME"/>' 
            # or fail gracefully if it doesn't exist
            layer_name = layer.get("name")
            if layer_name is None:
                continue
            
            # Get the corresponding layer from the registry or fail gracefully 
            # if it doesn't exist
            map_layer = self.layer_registry.get(layer_name)
            if map_layer is None:
                continue

            # Retrieve the data from the layer - e.g. '1,1,1,2,2,2' or fail 
            # gracefully if it doesn't exist
            data_element = layer.find("data")
            if data_element is None or data_element.text is None:
                continue

            # Convert the CSV data into a formatted integer python list using list 
            # comprehension
            tile_ids = [int(tile_id) for tile_id in (data_element.text.split(",")) if tile_id.strip()]

            # Validation check to ensure that the number of tile ids matches the 
            # calculated number of expected tiles
            if len(tile_ids) != (map_width * map_height):
                raise ValueError(f"Layer '{layer_name}' contains {len(tile_ids)} tiles, but expected {map_width * map_height}.")

            # Set a variable for the full 2D array of tiles
            tile_grid = []

            # Loop between each row of data so that we can convert the data into 
            # a 2D array
            for row_start in range(0, len(tile_ids), map_width):

                # Use slicing to get one row of tiles dynamically, depending 
                # on the map's width and add it to the grid
                tile_row = tile_ids[row_start:(row_start+map_width)]
                tile_grid.append(tile_row)

            loaded_tile_grids[map_layer] = tile_grid

        # Return it as a dataclass
        return MapData(
            width = map_width,
            height = map_height,
            layers = loaded_tile_grids,
            tilesets = loaded_tile_sets,
            tile_width = tile_width,
            tile_height = tile_height
        )