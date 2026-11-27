"""Setups global logging for the application.

Last updated: v0.0.2a

Functions:  
    setup_logger(Path) -> None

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


LOG_FILE_NAME = 'adventures_of_calderia.log'


def setup_logger(log_directory: Path) -> None:
    """Setups up the logging system via the logging dependancy.
    
    - USAGE
    # Root logger   
    logging.info(f"INFORMATION")
    
    # File specific logger
    local_logger = logging.getLogger(__name__)
    local_logger.debug(f"INFORMATION")
    local_logger.warning(f"INFORMATION")
    """

    # Directories for logging
    log_directory.mkdir(parents = True, exist_ok = True)
    log_file = log_directory / LOG_FILE_NAME
    
    # DEBUG in .log | INFO in console

    # Setup logger via a certain format 
    # (https://docs.python.org/3/howto/logging-cookbook.html#logging-cookbook)
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s | %(levelname)-8s | %(name)-12s | %(message)s',
        datefmt='%d/%m/%Y %H:%M:%S',
        filename=log_file,
        filemode='w'
    )

    # Define local handler to only send INFO to the console
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    # Console formatter
    formatter = logging.Formatter('%(asctime)s | %(levelname)-8s | %(name)-12s | %(message)s')
    console.setFormatter(formatter)

    # Get the root Logger
    root_logger = logging.getLogger() 

    # Prevent duplicate handlers when logging is reconfigured
    if root_logger.handlers:
        root_logger.handlers.clear()

    # Add the handler to the root Logger
    root_logger.addHandler(console)

    logging.info(f"Logger initialised.")