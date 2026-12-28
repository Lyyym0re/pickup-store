# Pickup Store

Учебный магазин с самовывозом. Сейчас доступен сервис склада с моделями товара и остатка. API отвечает на запрос проверки доступности.

## Запуск на Windows

Из корня репозитория в PowerShell с Python 3.13:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r services\inventory\requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir services/inventory --reload --port 8011
```

Откройте [Swagger UI](http://127.0.0.1:8011/docs) или проверьте API во втором окне PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8011/health
```

Ожидаемый ответ — `{"status":"ok"}`. Для этого запуска база данных не требуется.

## Склад

В `services/inventory/app/models.py` класс `Product` описывает товар и его цену. Класс `Stock` хранит количество товара на складе и в резерве. Свойство `available` вычисляет разницу между ними.
