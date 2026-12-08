# Gesture Recognition

Проєкт для розпізнавання статичних жестів руки за допомогою моделі, навченої в Teachable Machine.

## Підтримувані жести

- `like`
- `dislike`
- `peace`
- `openPalm`
- `fist`

## Технології

- Python 3.11.9
- TensorFlow 2.22.0
- Legacy Keras (`tf-keras`)
- NumPy
- Pillow
- OpenCV

## Структура проєкту

```text
gesture_recognition/
├── model/
│   ├── keras_model.h5
│   └── labels.txt
├── src/
├── ui/
├── test_images/
├── test_model.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Налаштування середовища

Створення віртуального середовища:

```powershell
py -3.11 -m venv .venv
```

Активація:

```powershell
.\.venv\Scripts\Activate.ps1
```

Встановлення залежностей:

```powershell
pip install -r requirements.txt
```

## Перевірка моделі

Запуск тесту із зображенням:

```powershell
python .\test_model.py ".\test_images\like.jpg"
```

## Поточний стан

- [x] Навчання моделі в Teachable Machine
- [x] Експорт моделі та міток
- [x] Налаштування Python-середовища
- [x] Виправлення сумісності зі старим форматом Keras
- [x] Успішне завантаження моделі
- [x] Перевірка прогнозу на тестовому зображенні
- [ ] Створення спільного модуля розпізнавання в `src/`
- [ ] Реалізація термінального інтерфейсу
- [ ] Реалізація графічного інтерфейсу

## Примітка

Модель очікує зображення розміром 224 × 224 пікселі з трьома RGB-каналами.

Для завантаження моделі використовується Legacy Keras через `TF_USE_LEGACY_KERAS=1`.