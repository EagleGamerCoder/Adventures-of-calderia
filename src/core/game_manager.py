"""This script manages the game and all of its components.

Last updated: v0.0.2a

Classes:
    (Global)
    GameManager('GameConfig') -> None
        initialise() -> None
        run() -> None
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

local_logger = logging.getLogger(__name__)


class GameManager:
    """Manages all aspects of the game."""

    def __init__(self, game_config: GameConfig) -> None:
        self.game_config = game_config

        self.window: Window | None = None

        self.initialised = False


    def initialise(self) -> None:
        """Initialise the game application/"""

        # Initialise pygame 
        pygame.init()

        # Initialise the game window
        self.window = Window(self.game_config.window)

        # Report initialisation
        self.initialised = True
        local_logger.info("Game initialised.")


    def run(self) -> None:
        """Entry point for running the game."""

        if not self.initialised:
            local_logger.fatal("Game must be initialised before running.")
            return

        local_logger.info("Game ran.")

        # Keep game running till running is false
        running = True
        while running:

            # Check for event if user has pushed any event in queue
            for event in pygame.event.get():

                # if event is of type quit then set running bool to false
                if event.type == pygame.QUIT:
                    running = False


    def shutdown(self) -> None:
        """Shuts down the game application."""

        local_logger.info("Shutting down game.")

        # Shuts down pygame
        if pygame.get_init():
            pygame.quit()

        # Report shutdown
        self.initialised = False
        local_logger.info("Game successfully shutdown.")