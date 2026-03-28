import logging
import config

def setup_logger():
    logger = logging.getLogger("crawler") #create a named logger
    #naming the logger because large programs can have multiple loggers
    logger.setLevel(logging.INFO)
    #log levels-->DEBUG,INFO,WARNING, ERROR, CRITICAL

    formatter = logging.Formatter(
        "%(asctime)s-%(levelname)s-%(message)s"
    )

    file_handler= logging.FileHandler(config.LOG_FILE) #SAVE LOGS INTO LOGS/SCRAPER.LOG
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger


"""
import modules
logging--> built-in python module
config--> uses the LOG_FILE path we defined 

"""