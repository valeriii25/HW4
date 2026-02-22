"""Очистка данных."""

import logging
from typing import Optional

import pandas as pd

from base_handler import AbstractProcessor


logger = logging.getLogger(__name__)


class DataFrameCleaner(AbstractProcessor):
    """Первичная очистка: удаление дублей и санитация строковых полей."""

    def _execute(self, df: pd.DataFrame) -> pd.DataFrame:
        """Выполняет очистку данных."""
        logger.info("Запуск очистки данных...")
        df_clean = df.drop_duplicates().copy()

        str_cols = df_clean.select_dtypes(include=['object']).columns
        df_clean[str_cols] = df_clean[str_cols].apply(
            lambda x: x.astype(str).str.replace(
                r'\xa0', ' ', regex=True).str.strip())
        return df_clean
