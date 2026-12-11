"""This script manages user input.

Last updated: v0.0.7a

Classes:
    (Global)
    InputManager() -> None
        process_event(pygame.event.Event, tuple[int, int] | None = None) -> None
        is_held(str) -> bool
        was_pressed(str) -> bool
        end_frame() -> None
        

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


class InputManager:
    """Manages user inputs and matches them to an action."""

    def __init__(self) -> None:
        # Use a .json in future versions - temporary for proof of concept 
        # + Use mouse interaction for menus 
        self.bindings: dict[str, int] = {
            "CONFIRM": pygame.K_RETURN,
            "CANCEL": pygame.K_ESCAPE,
            "UP": pygame.K_w,
            "DOWN": pygame.K_s,
            "LEFT": pygame.K_a,
            "RIGHT": pygame.K_d,
        }
        
        self.held: set[str] = set()
        self.pressed: set[str] = set()

        # MB1 clicks
        self.mouse_pressed: bool = False
        self.mouse_position: tuple[int, int] = (0, 0)


    def process_event(self, event: pygame.event.Event, mouse_position: tuple[int, int] | None = None) -> None:
        """Processes an individual event."""

        # Check it is a key input event
        if event.type in (pygame.KEYDOWN, pygame.KEYUP):

            for action, key in self.bindings.items():
                if event.key == key:

                    # Update the appropriate input sets
                    if event.type == pygame.KEYDOWN:

                        # Only register presses that arent already held
                        if action not in self.held:
                            self.pressed.add(action)

                        # Add to held even if it exists because set 
                        self.held.add(action)

                    # Discard unheld keys from the held set
                    # (Pressed keys are already cleared each frame)
                    else:
                        self.held.discard(action)

        # Check if it is a mouse press input event
        elif event.type == pygame.MOUSEBUTTONDOWN and mouse_position is not None:

            # Check MB1 Down
            if event.button == 1:
                self.mouse_pressed = True
                self.mouse_position = mouse_position

        # Check if it is a mouse motion input event
        elif event.type == pygame.MOUSEMOTION and mouse_position is not None:

            # Continually update the mouse position
            self.mouse_position = mouse_position



    def is_held(self, action: str) -> bool:
        """Check whether an action is being held."""

        return True if (action in self.held) else False


    def was_pressed(self, action: str) -> bool:
        """Check whether an action was pressed during the current frame."""

        return True if (action in self.pressed) else False


    def end_frame(self) -> None:
        """Clear temporary input information for the previous frame."""

        self.pressed.clear()
        self.mouse_pressed = False