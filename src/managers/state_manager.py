"""Controls the states and stores the active state.

Last updated: v0.0.7a

Classes:
    (Global)
    StateManager(InputManager) -> None
        set_state(BaseState) -> None
        update(float) -> None
        render(pygame.Surface) -> None
        render_ui(pygame.Surface, float, tuple[int, int]) -> None
        request_state(StateID) -> None
        process_transition() -> None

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
import logging

from states.base_state import BaseState
from states.state_id import StateID
from managers.input_manager import InputManager

from states.test_state import TestState
from states.test_two_state import TestTwoState
# States
from states.main_menu_state import MainMenuState

logger = logging.getLogger(__name__)


class StateManager:
    """Central coordinator for all states."""

    def __init__(self, input_manager: InputManager) -> None:
        self.input_manager = input_manager

        self.current_state: BaseState | None = None
        self.pending_state: StateID | None = None

        self.state_registry: dict[StateID, type[BaseState]] = {
            StateID.TEST: TestState,
            StateID.TEST_TWO: TestTwoState,
            StateID.MAIN_MENU: MainMenuState,
        }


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

        # Attempt to switch states if a request is present
        self.process_transition()


    def render(self, surface: pygame.Surface) -> None:
        """Renders (draws) the active state."""

        # Avoid rendering a state that doesn't exist
        if self.current_state is None:
            return

        # Forward the render call
        self.current_state.render(surface=surface)
        
    def render_ui(self, surface: pygame.Surface, scale_factor: float, offset: tuple[int, int]) -> None:
        """Renders (draws) the active UI elements."""

        # Avoid rendering a state that doesn't exist
        if self.current_state is None:
            return

        # Forward the render call
        self.current_state.render_ui(surface=surface, scale_factor=scale_factor, offset=offset)


    def request_state(self, state_id: StateID) -> None:
        """Receives requests from states to change the state."""

        self.pending_state = state_id


    def process_transition(self) -> None:
        """Process a transition between 2 states."""

        # No pending state means no transition
        if self.pending_state is None:
            return

        # Check if the pending state exists in the registry
        if self.pending_state not in self.state_registry:
            logger.warning(f"State '{self.pending_state}' is not registered.")
            self.pending_state = None
            return

        # Create the class for the corresponding state
        corresponding_state = self.state_registry[self.pending_state]
        new_state = corresponding_state(
            self.input_manager,
            self
        )

        # Set new state and clear the pending one
        self.set_state(new_state)
        self.pending_state = None