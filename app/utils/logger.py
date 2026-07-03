import logging
import os

def setup_logger(name="asset_pipeline"):
    
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # prevent duplicate handlers
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s"
    )

    # console handler
    ch = logging.StreamHandler()
    ch.setFormatter(formatter)

    # file handler
    fh = logging.FileHandler("logs/pipeline.log", encoding="utf-8")
    fh.setFormatter(formatter)

    logger.addHandler(ch)
    logger.addHandler(fh)

    return logger