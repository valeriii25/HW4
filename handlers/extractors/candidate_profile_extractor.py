"""Извлечение демографических данных."""

import logging
import re
from typing import Optional

import pandas as pd

from base_handler import AbstractProcessor


logger = logging.getLogger(__name__)


class CandidateProfileExtractor(AbstractProcessor):
    """Извлечение демографических данных (Пол, Возраст)."""

    def _get_gender(self, raw: str) -> int:
        """Определяет пол из строки."""
        s = str(raw).lower()
        return 0 if ('женщина' in s or 'female' in s) else 1

    def _get_age(self, raw: str) -> Optional[int]:
        """Извлекает возраст из строки."""
        match = re.search(r'(?P<age>\d+)\s+(?:год|лет|year)', str(raw))
        return int(match.group('age')) if match else None

    def _execute(self, df: pd.DataFrame) -> pd.DataFrame:
        """Выполняет извлечение демографических данных."""
        logger.info("Парсинг демографии...")
        src_col = 'Пол, возраст'

        df['Is_Male'] = df[src_col].apply(self._get_gender)
        df['Age'] = df[src_col].apply(self._get_age)

        if df['Age'].isnull().any():
            median_age = df['Age'].median()
            df['Age'] = df['Age'].fillna(median_age)

        return df
