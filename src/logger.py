import logging
import os
from datetime import datetime
from typing import Optional
from logging import Logger, FileHandler, StreamHandler, Formatter

Log_file = f"{datetime.now().strftime('%Y%m%d_%H-%M-%S')}.log"
logs_path = os.path.join(os.getcwd(), 'logs') #this create a folder named logs in current working directory
os.makedirs(logs_path, exist_ok=True)
LOG_FILE_PATH = os.path.join(logs_path, Log_file) #this create a file with current date and time in logs folder

print(logs_path)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)#this deatils will be added in log file with below message '2025-08-24 15:03:31,746 - root - INFO - here nirbhay function started'
logging.warning('here nirbhay function started')