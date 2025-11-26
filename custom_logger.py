import logging
import os


class LogGen:
    @staticmethod
    def loggen():
        # 1. Create a Logger
        logger = logging.getLogger("SeleniumTest")

        # 2. Ensure we add a FileHandler for automation.log if not present on this logger
        # Use logger.handlers instead of hasHandlers() to avoid skipping when root/ancestor
        # handlers exist (pytest config often adds handlers to the root logger).
        file_handler_exists = any(isinstance(h, logging.FileHandler) for h in logger.handlers)

        if not file_handler_exists:
            logger.setLevel(logging.INFO)

            # 3. Create a File Handler (Writes to automation.log in cwd)
            log_path = os.path.join(os.getcwd(), "automation.log")
            file_handler = logging.FileHandler(log_path, mode="w")  # 'w' overwrites old logs. Use 'a' to append.

            # 4. Create a Formatter (Time - Level - Message)
            formatter = logging.Formatter(
                "%(asctime)s: %(levelname)s: %(message)s",
                datefmt="%m/%d/%Y %I:%M:%S %p",
            )

            # 5. Connect everything
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)

            # Prevent messages from being propagated to ancestor (root) handlers (avoid duplicates)
            logger.propagate = False

        return logger