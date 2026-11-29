"""Main running file.

Last updated: v0.0.3a

Functions:
    main() -> None 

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

import logging
from pathlib import Path

from core.config import construct_config, GameConfig
from core.game_manager import GameManager
from utils.logger import setup_logger

# - PurePath
# Finds the path for the current file 
FILE_PATH = Path(__file__)
# Finds the path to the root of the project by 
# 2 parents and resolving any symlinks
ROOT_PATH = FILE_PATH.parent.parent.resolve()


def main() -> None:
    """Main execution entry point."""

    # Setup logging with the root path
    setup_logger(ROOT_PATH / "logs")

    # Set a variable for the game manager to be used on initialisation 
    # and shutdown.
    game_manager: GameManager | None = None

    try:
        # Construct config
        configuration = construct_config()
        if configuration == None:
            logging.critical(f"Game configuration is None.")
            return
    
        # Initialise GameManger
        game_manager = GameManager(configuration)
        game_manager.initialise()

        # Run the game
        game_manager.run()

    except Exception:
        logging.exception(f"An error occured.")
        return
    
    finally:
        # Shutdown game after user shutdown or error
        if game_manager is not None:
            game_manager.shutdown()
    

if __name__ == '__main__':
    main()