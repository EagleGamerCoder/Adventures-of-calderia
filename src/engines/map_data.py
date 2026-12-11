"""This script stores data of loaded maps in a dataclass.

Last updated: v0.0.7a

Classes:
    (Global)
    MapData() -> dataclass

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

from engines.map_layer import MapLayer
from engines.tileset import Tileset


@dataclass(slots=True)
class MapData:
    """Stores the information of a loaded map."""

    width: int
    height: int

    tile_width: int
    tile_height: int
    
    # 'field(default_factory=dict)' allows each instance to have its own dictionary
    layers: dict[MapLayer, list[list[int]]] = field(default_factory=dict)

    # Store all tileset dataclasses
    tilesets: list[Tileset] = field(default_factory=list)