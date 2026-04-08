import os

# Базовый URL сервиса
BASE_URL = "https://apimocker.com"

# Таймауты (в секундах)
DEFAULT_TIMEOUT = 10

# Лимиты для rate limiting (для информационных целей)
WRITE_LIMIT_PER_DAY = 100
READ_LIMIT_PER_15MIN = 1000

# Пагинация
DEFAULT_PAGE_LIMIT = 10

# Пути к директориям
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS_DIR = os.path.join(BASE_DIR, "logs")