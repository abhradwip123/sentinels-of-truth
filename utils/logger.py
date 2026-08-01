import logging


def get_logger(name: str):
    """
    Create and return a logger.

    The logger is used to display
    important project events in
    the terminal.
    """

    logger = logging.getLogger(
        name
    )

    logger.setLevel(
        logging.INFO
    )

    if not logger.handlers:

        handler = logging.StreamHandler()

        formatter = logging.Formatter(
            "%(asctime)s - "
            "%(name)s - "
            "%(levelname)s - "
            "%(message)s"
        )

        handler.setFormatter(
            formatter
        )

        logger.addHandler(
            handler
        )

    return logger