# Архитектура HW4

## Структура проекта

```
HW4/
├── cli.py                    # Точка входа CLI
├── pipeline.py               # Сборка пайплайна обработки
├── base_handler.py           # Базовый класс обработчика
├── handlers/                 # Модуль обработчиков данных
│   ├── constants.py          # Константы (CBR API, названия колонок)
│   ├── currency_service.py   # Сервис получения курсов валют
│   ├── cleaners/             # Очистка данных
│   │   ├── dataframe_cleaner.py
│   │   └── salary_normalizer.py
│   ├── extractors/           # Извлечение данных
│   │   ├── candidate_profile_extractor.py
│   │   └── professional_background_parser.py
│   ├── analyzers/            # Анализ данных
│   │   └── position_analyzer.py
│   ├── features/             # Генерация признаков
│   │   ├── feature_engineer.py
│   │   └── feature_interaction_builder.py
│   ├── selectors/            # Отбор данных
│   │   └── data_selector.py
│   └── processors/           # Финальная обработка
│       └── standardization_processor.py
├── docs/                     # Документация
├── README.md
├── requirements.txt
└── .gitignore
```

## Паттерн Chain of Responsibility

Проект использует паттерн "Цепочка ответственности" для обработки данных. Каждый обработчик выполняет одну задачу и передаёт данные следующему.

### Цепочка обработки

1. **DataFrameCleaner** — удаление дубликатов, санитация строк
2. **SalaryNormalizer** — конвертация зарплат в рубли
3. **CandidateProfileExtractor** — извлечение пола и возраста
4. **ProfessionalBackgroundParser** — парсинг опыта и образования
5. **PositionAnalyzer** — определение грейда и профессии
6. **FeatureEngineer** — географические и организационные признаки
7. **FeatureInteractionBuilder** — интерактивные признаки
8. **DataSelector** — удаление сырых колонок
9. **StandardizationProcessor** — стандартизация и разделение X/y

## Принципы проектирования

- **SRP**: Каждый обработчик отвечает за одну операцию
- **KISS**: Минимум абстракций, понятный код
- **PEP 8/257**: Соблюдение стандартов кодирования
