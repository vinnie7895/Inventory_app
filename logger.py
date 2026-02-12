import logging 

LOG_FILE = "app.log"

def setup_logger():
    logging.basicConfig(
        filename = LOG_FILE,
        level = logging.INFO,
        format = "%(asctime)s - %(levelname)s - %(message)s"
    )

def log_event(message):
    logging.info(message)

