import logging
import os
from config.settings import LOGS_DIR

os.makedirs(LOGS_DIR, exist_ok=True)

# Настройка корневого логгера
logger = logging.getLogger("api_tests")
logger.setLevel(logging.DEBUG)

# Форматтер
formatter = logging.Formatter('%(asctime)s | %(levelname)-8s | %(name)s:%(funcName)s:%(lineno)d - %(message)s')

# Обработчик для консоли
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)

# Обработчик для файла
file_handler = logging.FileHandler(os.path.join(LOGS_DIR, "api_tests.log"), encoding="utf-8")
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(formatter)

# Добавляем обработчики
logger.addHandler(console_handler)
logger.addHandler(file_handler)

__all__ = ["logger"]