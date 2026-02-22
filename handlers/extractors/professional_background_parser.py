"""Обработка опыта работы и образования."""

import logging
import re
from typing import Optional

import pandas as pd

from base_handler import AbstractProcessor


logger = logging.getLogger(__name__)


class ProfessionalBackgroundParser(AbstractProcessor):
    """Обработка опыта работы и уровня образования."""

    EXPERIENCE_CEILING_MONTHS = 600
    CAREER_START_AGE = 14

    def _parse_experience(self, raw: str) -> Optional[float]:
        """Извлекает опыт работы в месяцах."""
        if pd.isna(raw) or raw == 'Не указано':
            return None

        text = str(raw)
        years = re.search(r'(?P<y>\d+)\s+(?:год|лет)', text)
        months = re.search(r'(?P<m>\d+)\s+месяц', text)

        y_val = int(years.group('y')) if years else 0
        m_val = int(months.group('m')) if months else 0

        total_months = (y_val * 12) + m_val

        if total_months > self.EXPERIENCE_CEILING_MONTHS:
            return None

        return float(total_months) if (total_months > 0 or years or months) else None

    def _map_education(self, raw: str) -> int:
        """Определяет уровень образования."""
        text = str(raw).lower()
        mapping = {
            'высшее': 3, 'higher': 3,
            'неоконченное высшее': 2, 'incomplete': 2,
            'среднее специальное': 1, 'special': 1,
            'среднее': 0, 'secondary': 0
        }

        for key, level in mapping.items():
            if key in text:
                return level
        return 2

    def _validate_experience_vs_age(self, experience_months: float, age: float) -> float:
        """Корректирует опыт относительно возраста."""
        max_possible = (age - self.CAREER_START_AGE) * 12
        if max_possible <= 0:
            return 0.0
        return min(experience_months, max_possible)

    def _execute(self, df: pd.DataFrame) -> pd.DataFrame:
        """Выполняет обработку опыта и образования."""
        logger.info("Анализ опыта и образования...")

        exp_col = 'Опыт (двойное нажатие для полной версии)'
        df['Experience_Total_Months'] = df[exp_col].apply(self._parse_experience)
        
        exp_median = df['Experience_Total_Months'].median()
        df['Experience_Total_Months'] = df['Experience_Total_Months'].fillna(exp_median)

        if 'Age' in df.columns:
            df['Experience_Total_Months'] = df.apply(
                lambda row: self._validate_experience_vs_age(
                    row['Experience_Total_Months'], row['Age']),
                axis=1)
            df.loc[df['Experience_Total_Months'] < 0, 'Experience_Total_Months'] = exp_median
            logger.info("Выполнена валидация опыта относительно возраста.")

        df['Education_Code'] = df['Образование и ВУЗ'].apply(self._map_education)
        return df
