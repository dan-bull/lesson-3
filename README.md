# Домашнє завдання №3: Docker & TorchScript

Цей репозиторій містить рішення для оптимізації Docker-образів для ML-моделі (MobileNetV2).

## Структура проєкту
- `install_dev_tools.sh` - Bash-скрипт для налаштування середовища (Linux/Debian).
- `export_model.py` - Скрипт для завантаження та конвертації моделі у TorchScript (`model.pt`).
- `inference.py` - Скрипт для класифікації зображень.
- `Dockerfile.fat` - Базовий образ (великий розмір).
- `Dockerfile.slim` - Оптимізований образ (multi-stage + CPU only).

## Інструкція із запуску

### 1. Підготовка (локально)
Згенеруйте файл моделі:
```bash
python3 export_model.py

Має з'явитися файл model.pt.

2. Збірка Docker-образів
Зберіть Fat та Slim версії:

Bash

# Fat image
docker build -f Dockerfile.fat -t ml-fat .

# Slim image
docker build -f Dockerfile.slim -t ml-slim .
3. Запуск та перевірка
Для тестування необхідний файл зображення (наприклад, test.jpg) у папці проєкту.

Запуск Fat-образу:

Bash

docker run --rm ml-fat test.jpg
Запуск Slim-образу:

Bash

docker run --rm ml-slim test.jpg
Результати
Порівняння розмірів та аналіз знаходяться у файлі comparison.txt.


Збережи файл (`Cmd + S`) і закрий редактор.

### Крок 3: Оновити Git та Архів

Оскільки ми додали новий файл, треба обов'язково оновити репозиторій та архів.

1.  **Git (додаємо файл у гілку):**
    ```bash
    git add README.md
    git commit -m "Add README with instructions"
    git push
    ```

2.  **Перепаковуємо архів (для LMS):**
    Вийди на рівень вище і створи архів заново:
    ```bash
    cd ..
    zip -r HW3_Final_v2.zip lesson-3/
    ```

Тепер точно все готово! Можеш здавати `HW3_Final_v2.zip`.