# Muslim

Небольшое консольное приложение `muslim_app.py` помогает исследовать список
имен пользователей, сохранённый в `dzhambetovmuslim21.json`.

## Установка и запуск

1. Убедитесь, что установлен Python 3.10 или новее.
2. Запустите одно из действий:

```bash
python muslim_app.py summary
python muslim_app.py export usernames.csv
```

Дополнительно можно указать собственный JSON-файл с именами:

```bash
python muslim_app.py --dataset path/to/file.json summary
```

Команда `summary` выводит статистику по данным, а `export` сохраняет уникальные
имена пользователей в CSV-файл.
