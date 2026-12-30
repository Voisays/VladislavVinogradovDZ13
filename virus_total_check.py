#!/usr/bin/env python3
"""
virus_total_check.py

Скрипт запрашивает отчёт о сканировании файла через публичный API VirusTotal.

ПЕРЕД ЗАПУСКОМ:
1. Установи библиотеку requests:
   pip install requests
2. Получи бесплатный API-ключ на virustotal.com (регистрация → меню пользователя → API Key)
3. Задай ключ одним из способов:
   - Переменная окружения: export VT_API_KEY="твой_ключ"
   - Или впиши ключ в переменную API_KEY ниже

ЗАПУСК:
   python virus_total_check.py

РЕЗУЛЬТАТ:
   - JSON-ответ выводится в консоль
   - JSON-ответ сохраняется в файл scan_result.json
"""

import json
import os
import sys

import requests

# ============ НАСТРОЙКИ ============
# Способ 1 (рекомендуется): переменная окружения VT_API_KEY
# Способ 2: вписать ключ сюда (не рекомендуется для публичных репозиториев)
API_KEY = os.environ.get("VT_API_KEY", "ВСТАВЬТЕ_ВАШ_API_КЛЮЧ_ЗДЕСЬ")

# SHA-256 хеш файла для запроса (по умолчанию — тестовый файл EICAR)
FILE_HASH = "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"

# Имя файла для сохранения результата
OUTPUT_FILE = "scan_result.json"
# ====================================


def main():
    # Проверка наличия API-ключа
    if not API_KEY or API_KEY == "ВСТАВЬТЕ_ВАШ_API_КЛЮЧ_ЗДЕСЬ":
        print("Ошибка: не задан API-ключ VirusTotal.")
        print("Задай переменную окружения VT_API_KEY или впиши ключ в скрипт.")
        sys.exit(1)

    # Заголовки запроса с авторизацией
    headers = {
        "x-apikey": API_KEY,
        "Accept": "application/json",
    }

    # URL запроса отчёта о файле
    url = f"https://www.virustotal.com/api/v3/files/{FILE_HASH}"

    print(f"Запрос отчёта для файла с SHA-256: {FILE_HASH}")
    print(f"URL: {url}")
    print("-" * 60)

    try:
        # Выполнение GET-запроса
        response = requests.get(url, headers=headers, timeout=30)

        # Проверка HTTP-статуса
        response.raise_for_status()

        # Парсинг JSON
        data = response.json()

        # Вывод JSON в консоль
        print(json.dumps(data, indent=2, ensure_ascii=False))

        # Сохранение JSON в файл
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        print("-" * 60)
        print(f"JSON-ответ сохранён в файл: {OUTPUT_FILE}")

    except requests.exceptions.HTTPError as e:
        print(f"HTTP-ошибка: {e}")
        print(f"Ответ сервера: {response.text}")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Ошибка соединения: {e}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Ошибка парсинга JSON: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()


