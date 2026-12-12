"""This script manages the game and all of its components.

Last updated: v0.0.7a

Classes:
    (Global)
    GameManager('GameConfig') -> None
        initialise() -> None
        run() -> None
        handle_events() -> None
        update(float) -> None
        render() -> None
        shutdown() -> None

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

from core.config import GameConfig
from engines.window import Window
from managers.state_manager import StateManager
from managers.rendering_manager import RenderingManager
from managers.input_manager import InputManager

from states.main_menu_state import MainMenuState

local_logger = logging.getLogger(__name__)


class GameManager:
    """Manages all aspects of the game."""

    def __init__(self, game_config: GameConfig) -> None:
        self.game_config = game_config

        self.window: Window | None = None
        self.state_manager: StateManager | None = None
        self.rendering_manager: RenderingManager | None = None
        self.input_manager: InputManager | None = None

        self.clock: pygame.time.Clock | None = None

        self.running = False
        self.initialised = False


    def initialise(self) -> None:
        """Initialise the game application."""

        # Initialise pygame 
        pygame.init()

        # Initialise the game window
        self.window = Window(self.game_config.window)

        # Initialise the Input Manager
        self.input_manager = InputManager()

        # Initialise the State Manager
        self.state_manager = StateManager(self.input_manager)

        # Initialise the Rendering Manager
        self.rendering_manager = RenderingManager(self.state_manager, self.window)

        # Initialise the game clock to measure elapsed time between frames
        # and limits the maximum frame rate to the configured target
        self.clock = pygame.time.Clock()

        # Start with main menu state
        self.state_manager.set_state(MainMenuState(self.input_manager, self.state_manager, self.game_config.menu))

        # Report initialisation
        self.initialised = True
        local_logger.info("Game initialised.")


    def run(self) -> None:
        """Entry point for running the game."""

        if not self.initialised:
            local_logger.critical("Game must be initialised before running.")
            return

        local_logger.info("Game ran.")

        if self.clock is None:
            local_logger.critical("Clock is not set.")
            return

        # Keep game running till running is false
        self.running = True
        while self.running:

            # - Handle game events
            self.handle_events()

            # Checks if the game has been exited mid-processing and breaks if 
            # it has to prevent the current frame from finishing
            if not self.running:
                break

            # - Update state
            # Calculate delta time
            delta_time = self.clock.tick(self.game_config.target_fps) / 1000.0
            self.update(delta_time)

            # - Render state
            self.render()

            # End frame & clear inputs
            if self.input_manager is not None:
                self.input_manager.end_frame()


    def handle_events(self) -> None:
        """Handle game events."""

        # Check for event if user has pushed any event in queue
        for event in pygame.event.get():

            # Ignore inputs if the InputManager or the RenderingManager are not set
            if self.input_manager is not None and self.rendering_manager is not None:

                # Process inputs
                if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.MOUSEMOTION:

                   # Passes the calculated vitual position if the event is a mouse action
                   self.input_manager.process_event(event, self.rendering_manager.calculate_virtual_position(event.pos))
                else:
                    self.input_manager.process_event(event)

            # Shutdown game
            if event.type == pygame.QUIT:
                self.running = False
                
        
    def update(self, delta_time: float) -> None:
        """Forward update calls to the active state."""

        # Ignore calls if the StateManager is not set
        if self.state_manager is not None:
            self.state_manager.update(delta_time)


    def render(self) -> None:
        """Call rendering logic."""

        # Ignore rendering if the RenderingManager is not set
        if self.rendering_manager is not None:
            self.rendering_manager.clear()
            self.rendering_manager.render()
            self.rendering_manager.present()


    def shutdown(self) -> None:
        """Shuts down the game application."""

        local_logger.info("Shutting down game.")

        # Shuts down pygame
        if pygame.get_init():
            pygame.quit()

        # Report shutdown
        self.initialised = False
        local_logger.info("Game successfully shutdown.")