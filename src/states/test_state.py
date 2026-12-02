from __future__ import annotations
from typing import TYPE_CHECKING

import pygame

from states.base_state import BaseState
from states.state_id import StateID
from managers.input_manager import InputManager
if TYPE_CHECKING:
    from managers.state_manager import StateManager


class TestState(BaseState):
    """Test state."""

    def __init__(self, input_manager: InputManager, state_manager: StateManager) -> None:
        super().__init__(input_manager, state_manager)


    def render(self, surface: pygame.Surface) -> None:

        # Left, Top, Width, Height
        rect = pygame.Rect(5, 5, 10, 10)
        
        pygame.draw.rect(
            surface=surface,
            color=(255, 0, 0),
            rect=rect,
            width=1,
        )

    def update(self, delta_time: float) -> None:
        if self.input_manager.was_pressed("CONFIRM"):
            print(f"Requesting test two state")
            self.state_manager.request_state(StateID.MAIN_MENU)

        if self.input_manager.is_held("UP"):
            print(f"up")