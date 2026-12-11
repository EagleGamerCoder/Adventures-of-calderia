"""This script handles the animated screen for the main menu.

Last updated: v0.0.7a

Classes:
    (Global)
    MenuPreview(MenuPreviewConfig) -> None
        load_location() -> None
        next_location() -> None
        update(float) -> None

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

from ui.menu.preview_phase import PreviewPhase
from ui.menu.preview_location import PreviewLocation
from core.config import MenuPreviewConfig

class MenuPreview:
    """Manages the animated main menu scenery."""

    def __init__(self, config: MenuPreviewConfig) -> None:
        self.config = config
        
        # Used for animation timings
        self.elapsed_time: float = 0.0

        # Attributes of the camera
        self.camera_x: float = 0.0
        self.pan_duration: float = self.config.pan_duration
        self.camera_speed: float = self.config.camera_speed

        # Attributes of the transition fade
        self.transition_opacity: float = 255.0
        self.transition_duration: float = self.config.transition_duration

        # Stores the current animation phase
        self.current_phase: PreviewPhase = PreviewPhase.FADE_IN

        # Locations for the camera to view
        self.locations: list[PreviewLocation] = []
        self.current_location_index: int = 0

        # Load locations
        self.load_locations()


    @property
    def current_location(self) -> PreviewLocation | None:
        """Returns the currently selected preview location."""
        # 'self.current_location'

        # Presence check of locations
        if not self.locations:
            return None

        # Range check of the current index
        if not 0 <= self.current_location_index < len(self.locations):
            return None

        # Return curr location
        return self.locations[self.current_location_index]


    def load_locations(self) -> None:
        """Registers the available preview locations."""

        self.locations = [
            PreviewLocation("Forest", "assets/maps/test_clearing.tmx"),
        ] 


    def next_location(self) -> None:
        """Switches to the next available preview location."""

        if not self.locations:
            return

        self.current_location_index += 1

        # Loop around if the index is bigger than the length of the list
        if self.current_location_index >= len(self.locations):
            self.current_location_index = 0


    def update(self, delta_time: float) -> None:
        """Updates the menu preview animation."""

        # Store the new delta time of the frames
        self.elapsed_time += delta_time

        # Handle fade-in phase
        if self.current_phase == PreviewPhase.FADE_IN:
            # Animate the transition overlay to become transparent
            self.transition_opacity -= (255.0 / self.transition_duration) * delta_time

            # Switch to next phase
            if self.transition_opacity <= 0:
                self.transition_opacity = 0.0
                self.elapsed_time = 0.0
                self.current_phase = PreviewPhase.PANNING

        # Handle panning phase
        elif self.current_phase == PreviewPhase.PANNING:
            # Calculate the camera's horizontal (x) movement
            self.camera_x += self.camera_speed * delta_time

            # Switch to next phase
            if self.elapsed_time >= self.pan_duration:
                self.elapsed_time = 0.0
                self.current_phase = PreviewPhase.FADE_OUT

        # Handle fade-out phase
        elif self.current_phase == PreviewPhase.FADE_OUT:
            # Animate the transition overlay to become opaque
            self.transition_opacity += (255.0 / self.transition_duration) * delta_time

            # Switch to next phase
            if self.transition_opacity >= 255:
                self.transition_opacity = 255.0
                self.elapsed_time = 0.0
                self.current_phase = PreviewPhase.NEXT_LOCATION

        # Handle next-location phase
        elif self.current_phase == PreviewPhase.NEXT_LOCATION:
            # Reset the camera & switch the location
            self.camera_x = 0.0
            self.next_location()

            # Switch to next phase
            self.elapsed_time = 0.0
            self.current_phase = PreviewPhase.FADE_IN