"""Отбор колонок данных."""

import logging

import pandas as pd

from base_handler import AbstractProcessor
from handlers.constants import CITY_COLUMN


logger = logging.getLogger(__name__)

COLUMNS_TO_DROP = [
    'Пол, возраст',
    'ЗП',
    'Ищет работу на должность:',
    CITY_COLUMN,
    'Занятость',
    'График',
    'Опыт (двойное нажатие для полной версии)',
    'Последенее/нынешнее место работы',
    'Последеняя/нынешняя должность',
    'Образование и ВУЗ',
    'Обновление резюме',
    'Авто'
]


class DataSelector(AbstractProcessor):
    """Удаление сырых текстовых колонок и формирование итогового датасета."""

    def _execute(self, df: pd.DataFrame) -> pd.DataFrame:
        """Выполняет отбор колонок."""
        logger.info("Финальный отбор колонок...")

        existing_drop = [c for c in COLUMNS_TO_DROP if c in df.columns]
        result = df.drop(columns=existing_drop)
        
        dropped_count = len(existing_drop)
        remaining_count = len(result.columns)
        logger.info(f"Удалено {dropped_count} сырых колонок, осталось {remaining_count} признаков")
        
        return result
