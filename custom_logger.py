import logging
import os
import sys


class LogGen:
    @staticmethod
    def loggen():
        logger = logging.getLogger("SeleniumTest")

        # FIX: Check logger.handlers directly instead of hasHandlers()
        # hasHandlers() returns True if the ROOT logger has handlers (which pytest does),
        # causing this setup to be skipped incorrectly.
        if not logger.handlers:
            logger.setLevel(logging.INFO)

            # 1. File Handler (Writes to automation.log)
            log_path = os.path.join(os.getcwd(), "automation.log")
            # Mode 'w' clears the log file on every run. Change to 'a' to append.
            file_handler = logging.FileHandler(log_path, mode="w")

            # 2. Stream Handler (Writes to Console -> Captured by Pytest Report)
            stream_handler = logging.StreamHandler(sys.stdout)

            # 3. Formatter
            formatter = logging.Formatter(
                "%(asctime)s: %(levelname)s: %(message)s",
                datefmt="%m/%d/%Y %I:%M:%S %p",
            )
            file_handler.setFormatter(formatter)
            stream_handler.setFormatter(formatter)

            # 4. Add Handlers
            logger.addHandler(file_handler)
            logger.addHandler(stream_handler)

            # Prevent propagation to root logger to avoid double printing in console
            logger.propagate = False

        return logger