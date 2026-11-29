"""Controls the states and stores the active state.

Last updated: v0.0.3a

Classes:
    (Global)
    StateManager() -> None
        set_state(BaseState) -> None
        update(float) -> None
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

from states.base_state import BaseState


class StateManager:
    """Central coordinator for all states."""

    def __init__(self) -> None:
        self.current_state: BaseState | None = None


    def set_state(self, state: BaseState) -> None:
        """Sets the new active state."""

        # Avoid shifting state to an already active state
        if self.current_state is state:
            return
        
        # Avoid changing to states that don't have a passed value
        if state is None:
            return

        # Exit old state
        if self.current_state is not None:
            self.current_state.exit()

        # Replace state
        self.current_state = state

        # Enter new state
        self.current_state.enter()


    def update(self, delta_time: float) -> None:
        """Updates the active state."""

        # Avoid updating a state that doesn't exist
        if self.current_state is None:
            return

        # Forward update call
        self.current_state.update(delta_time=delta_time)


    def render(self, surface: pygame.Surface) -> None:
        """Renders (draws) the active state."""

        # Avoid rendering a state that doesn't exist
        if self.current_state is None:
            return

        # Forward render call
        self.current_state.render(surface=surface)