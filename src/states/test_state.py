import pygame

from states.base_state import BaseState

class TestState(BaseState):
    """Test state."""

    def render(self, surface: pygame.Surface) -> None:

        # Left, Top, Width, Height
        rect = pygame.Rect(5, 5, 10, 10)
        
        pygame.draw.rect(
            surface=surface,
            color=(255, 0, 0),
            rect=rect,
            width=1,
        )