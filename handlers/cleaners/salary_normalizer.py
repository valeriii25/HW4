"""Нормализация зарплат."""

import logging
import re
from typing import Any, Optional

import pandas as pd

from base_handler import AbstractProcessor
from handlers.currency_service import CurrencyService


logger = logging.getLogger(__name__)


class SalaryNormalizer(AbstractProcessor):
    """Преобразование зарплат к единой валюте (RUB)."""

    def __init__(self, successor: Optional['AbstractProcessor'] = None):
        super().__init__(successor)
        self.rates = CurrencyService.fetch_rates()

    def _convert_currency(self, raw_value: Any) -> Optional[float]:
        """Конвертирует зарплату в рубли."""
        if pd.isna(raw_value) or str(raw_value).lower() == 'nan':
            return None

        match = re.search(
            r'(?P<amount>[\d\s]+)\s*(?P<currency>\D+)',
            str(raw_value))
        if not match:
            return None

        try:
            val_str = match.group('amount').replace(' ', '')
            curr_str = match.group('currency').strip()
            amount = float(val_str)
            multiplier = self.rates.get(
                curr_str, self.rates.get(curr_str.upper(), 1.0))
            return amount * multiplier
        except (ValueError, AttributeError):
            return None

    def _execute(self, df: pd.DataFrame) -> pd.DataFrame:
        """Выполняет нормализацию зарплат."""
        logger.info("Обработка и нормализация зарплат...")
        target_col = 'Salary_RUB'

        df[target_col] = df['ЗП'].apply(self._convert_currency)
        df_filtered = df.dropna(subset=[target_col]).copy()

        if df_filtered.empty:
            logger.warning("После парсинга зарплат не осталось данных!")
            return df_filtered

        clean_df = df_filtered[
            (df_filtered[target_col] > 5000) & 
            (df_filtered[target_col] < 1_000_000)
        ]

        dropped_count = len(df_filtered) - len(clean_df)
        logger.info(f"Отброшено {dropped_count} выбросов.")

        return clean_df
