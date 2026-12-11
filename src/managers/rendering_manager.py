"""This script renders the current state.

Last updated: v0.0.7a

Classes:
    (Global)
    RenderingManager(StateManager, Window) -> None
        calculate_scaled_size() -> tuple[int, int]
        calculate_scaled_position(tuple[int, int]) -> tuple[int, int]
        calculate_virtual_position(self, position: tuple[int, int]) -> tuple[int, int]:
        clear() -> None
        render() -> None
        present() -> None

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

from managers.state_manager import StateManager
from engines.window import Window


class RenderingManager:
    """Renders the currently active state."""

    def __init__(self, state_manager: StateManager, window: Window) -> None:
        self.state_manager = state_manager
        self.window = window

        # Virtual game surface
        self.game_surface = pygame.Surface((self.window.width, self.window.height))


    def calculate_scaled_size(self) -> tuple[int, int]:
        """Calculates surface dimensions when scaled."""

        # Get the dimensions of the display surface
        window_width, window_height = self.window.window.get_size()

        # Get the dimensions of the game surface
        game_width, game_height = self.game_surface.get_size()

        # Find the scale factor 
        scale_factor = min((window_width/game_width), (window_height/game_height))

        # Return the final calculation of the dimensions as a tuple
        return (int(game_width * scale_factor), int(game_height * scale_factor))


    def calculate_scaled_position(self, scaled_size: tuple[int, int]) -> tuple[int, int]:
        """Calculates the position to centre the scaled game surface."""

        # Unpack the scaled dimensions
        scaled_width, scaled_height = scaled_size

        # Get the dimensions of the display surface
        window_width, window_height = self.window.window.get_size()

        # Calculate the offsets
        offset_x, offset_y = ((window_width - scaled_width) / 2), ((window_height - scaled_height) / 2)

        # Return the offsets
        return int(offset_x), int(offset_y)


    def calculate_virtual_position(self, position: tuple[int, int]) -> tuple[int, int]:
        """Convert a set of coords into a new set of coords that are affected by the game's virtual display surface."""

        # Extract the mouse coords
        mouse_x, mouse_y = position

        # Calculate and extract the offset position coords
        scaled_size = self.calculate_scaled_size()
        scaled_position = self.calculate_scaled_position(scaled_size)
        offset_x, offset_y = scaled_position

        # Get the scale factor
        scale_factor = scaled_size[0] / self.game_surface.get_width()

        # Calculate the adjusted values
        adjusted_x = mouse_x - offset_x
        adjusted_y = mouse_y - offset_y

        # Divide by the SF to get the final virtual values
        final_x = adjusted_x / scale_factor
        final_y = adjusted_y / scale_factor

        return int(final_x), int(final_y)


    def clear(self) -> None:
        """Clears the previous frame.""" 

        # Clears the game surface
        self.game_surface.fill((10, 10, 10))

        # Clears the window surface
        self.window.window.fill((0, 0, 0))


    def render(self) -> None:
        """Requests the active state to draw itself."""

        # Renders the state via the StateManager
        self.state_manager.render(self.game_surface)


    def present(self) -> None:
        """Displays the completed game frame."""

        # Transform the game surface to the correct scaled size and calculate the scaled position
        scaled_size = self.calculate_scaled_size()
        scaled_surface = pygame.transform.scale(self.game_surface, scaled_size)
        scaled_position = self.calculate_scaled_position(scaled_size)

        # Find the scale factor 
        scale_factor = scaled_size[0] / self.game_surface.get_width()  

        # Blit the window to make the correct dimension changes
        self.window.window.blit(scaled_surface, scaled_position)

        # Render UI using the scale factor
        self.state_manager.render_ui(self.window.window , scale_factor, scaled_position)

        # Displays the completed frame using pygame
        pygame.display.flip()