# HW4: Препроцессинг данных резюме HeadHunter

Пайплайн обработки и очистки данных резюме с использованием паттерна Chain of Responsibility.

## Описание проекта

Проект реализует препроцессинг сырых данных резюме с hh.ru:
- Очистка и нормализация данных
- Конвертация зарплат в рубли
- Извлечение демографических признаков
- Анализ профессионального опыта
- Генерация интерактивных признаков
- Стандартизация данных

## Системные требования

- Python 3.10+
- Операционная система: Windows / Linux / macOS

## Зависимости

```
pandas>=2.0.0
numpy>=1.24.0
scikit-learn>=1.5.0
requests>=2.32.0
```

## Настройка окружения

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

## Точка входа

- `cli.py` — CLI для запуска обработки данных

## Запуск

```bash
python cli.py <путь_к_csv_файлу>
```

Пример:
```bash
python cli.py data/resumes.csv
```

## Выходные данные

После выполнения создаются файлы:
- `x_data.npy` — матрица признаков (стандартизованная)
- `y_data.npy` — целевая переменная (log1p от зарплаты)

## Архитектура проекта

```
HW4/
├── cli.py                    # CLI для запуска
├── pipeline.py               # Сборка пайплайна
├── base_handler.py           # Базовый класс обработчика
└── handlers/                 # Обработчики данных
    ├── constants.py          # Константы
    ├── currency_service.py   # Сервис курсов валют
    ├── cleaners/             # Очистка данных
    ├── extractors/           # Извлечение данных
    ├── analyzers/            # Анализ данных
    ├── features/             # Генерация признаков
    ├── selectors/            # Отбор данных
    └── processors/           # Финальная обработка
```

Подробнее: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

## Цепочка ответственности

Пайплайн собирается в `pipeline.py`:
1. `DataFrameCleaner` — первичная очистка
2. `SalaryNormalizer` — конвертация зарплат
3. `CandidateProfileExtractor` — демография
4. `ProfessionalBackgroundParser` — опыт и образование
5. `PositionAnalyzer` — анализ должностей
6. `FeatureEngineer` — географические признаки
7. `FeatureInteractionBuilder` — интерактивные признаки
8. `DataSelector` — отбор колонок
9. `StandardizationProcessor` — стандартизация
