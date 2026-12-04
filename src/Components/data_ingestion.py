import sys
from src.exception import CustomException
from src.logger import logging

try:
    a = 10 / 0

except Exception as e:
    logging.info('Division by zero')
    raise CustomException(e, sys)