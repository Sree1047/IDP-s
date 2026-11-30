"""Logger factory: console + file logging."""
import logging
import os

from utils.config_reader import ROOT

_LOG_DIR = os.path.join(ROOT, "reports", "logs")


def get_logger(name):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s [%(process)d] %(levelname)s %(name)s - %(message)s")
    console = logging.StreamHandler()
    console.setFormatter(fmt)
    logger.addHandler(console)
    os.makedirs(_LOG_DIR, exist_ok=True)
    file_handler = logging.FileHandler(os.path.join(_LOG_DIR, "framework.log"), encoding="utf-8")
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)
    return logger
