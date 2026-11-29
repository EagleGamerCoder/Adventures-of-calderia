"""Setups global logging for the application.

Last updated: v0.0.3a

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
    log_file_path = log_directory / 'adventures_of_calderia.log'
    
    # Setup logger via a certain format 
    # (https://docs.python.org/3/howto/logging-cookbook.html#logging-cookbook)
    # TIME | LEVEL | NAME | MSG
    logging_format = '%(asctime)s | %(levelname)-8s | %(name)-12s | %(message)s' 
    # DAY/MONTH/YEAR HOUR:MINUTE:SECOND 
    date_format = '%d/%m/%Y %H:%M:%S'

    # Reusable formatter for all logs
    formatter = logging.Formatter(fmt=logging_format, datefmt=date_format)

    # - Console Handling
    # Console handler to send logs to the console (or terminal)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    # Send INFO+ to the console
    console_handler.setLevel(logging.INFO)

    # - File Handling
    # File handler to send logs to the given file
    file_handler = logging.FileHandler(filename=log_file_path, encoding="utf-8")
    file_handler.setFormatter(formatter)
    # Send DEBUG+ to the file
    file_handler.setLevel(logging.DEBUG)

    # Get the Root Logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG) 

    # Prevent duplicate handlers when logging is reconfigured
    if root_logger.handlers:
        root_logger.handlers.clear()

    # Add the handlers to the root Logger
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)

    logging.info(f"Logger initialised.") 