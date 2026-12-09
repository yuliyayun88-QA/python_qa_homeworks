import os

from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

base_url = "https://ru.yougile.com/api-v2"

# API-ключ берём из переменной окружения
api_key = os.environ.get("YOUGILE_API_KEY", "")
