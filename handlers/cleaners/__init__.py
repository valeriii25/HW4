"""Пакет cleaners с очистчиками данных."""

from .dataframe_cleaner import DataFrameCleaner
from .salary_normalizer import SalaryNormalizer

__all__ = ["DataFrameCleaner", "SalaryNormalizer"]
