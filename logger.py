import logging
import sys

def setup_logger(name='local_business_monitor', level=logging.INFO, log_file=None):
    """
    Sets up a logger for the application.

    Args:
        name (str): The name of the logger. Defaults to 'local_business_monitor'.
        level (int): The logging level. Defaults to logging.INFO.
        log_file (str, optional): The path to a file to log to. If None,
                                  logs will only go to the console. Defaults to None.

    Returns:
        logging.Logger: The configured logger object.
    """
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Prevent duplicate handlers if logger is already configured
    if (logger.hasHandlers()):
        logger.handlers.clear()

    # Create console handler and set level and formatter
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(level)
    ch.setFormatter(formatter)
    logger.addHandler(ch)

    # Create file handler if log_file is specified
    if log_file:
        fh = logging.FileHandler(log_file)
        fh.setLevel(level)
        fh.setFormatter(formatter)
        logger.addHandler(fh)

    return logger

# Example usage (this part is for demonstration and not part of the main function)
if __name__ == "__main__":
    # Setup logger with console output only
    console_logger = setup_logger()
    console_logger.info("This is an informational message to the console.")
    console_logger.warning("This is a warning message to the console.")

    # Setup logger with both console and file output
    file_logger = setup_logger(log_file='app.log')
    file_logger.info("This is an informational message to the console and file.")
    file_logger.error("This is an error message to the console and file.")

    # Example of different log levels
    debug_logger = setup_logger(level=logging.DEBUG)
    debug_logger.debug("This is a debug message.")
    debug_logger.info("This is an info message.")