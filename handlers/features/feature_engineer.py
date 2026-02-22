"""Генерация географических признаков."""

import logging

import pandas as pd

from base_handler import AbstractProcessor
from handlers.constants import CITY_COLUMN


logger = logging.getLogger(__name__)

METROPOLIS_CITIES = frozenset([
    'москва', 'санкт-петербург', 'новосибирск', 'екатеринбург',
    'казань', 'нижний новгород', 'челябинск', 'самара', 'омск',
    'ростов-на-дону', 'уфа', 'красноярск', 'воронеж', 'пермь', 'волгоград'
])

MOSCOW_INDICATORS = ('москва', 'moscow', 'мск', 'зеленоград')

SPB_INDICATORS = ('санкт-петербург', 'петербург', 'спб', 'питер',
                  'st. petersburg', 'saint petersburg')

CIS_CAPITALS = frozenset([
    'минск', 'киев', 'алматы', 'астана', 'ташкент', 'баку',
    'тбилиси', 'ереван', 'бишкек', 'душанбе', 'кишинёв', 'кишинев'
])


class FeatureEngineer(AbstractProcessor):
    """Генерация географических и организационных признаков."""

    def _extract_city_name(self, city_field: str) -> str:
        """Извлекает название города из поля."""
        return str(city_field).split(',')[0].strip().lower()

    def _is_metropolis(self, city_field: str) -> int:
        """Проверяет, является ли город миллионником."""
        city = self._extract_city_name(city_field)
        return 1 if city in METROPOLIS_CITIES else 0

    def _is_moscow(self, city_field: str) -> int:
        """Проверяет, является ли город Москвой."""
        city = self._extract_city_name(city_field)
        return 1 if any(ind in city for ind in MOSCOW_INDICATORS) else 0

    def _is_spb(self, city_field: str) -> int:
        """Проверяет, является ли город Санкт-Петербургом."""
        city = self._extract_city_name(city_field)
        return 1 if any(ind in city for ind in SPB_INDICATORS) else 0

    def _is_cis_city(self, city_field: str) -> int:
        """Проверяет, является ли город столицей СНГ."""
        city = self._extract_city_name(city_field)
        return 1 if city in CIS_CAPITALS else 0

    def _execute(self, df: pd.DataFrame) -> pd.DataFrame:
        """Выполняет генерацию признаков."""
        logger.info("Генерация признаков...")

        df['Ready_to_Relocate'] = df[CITY_COLUMN].apply(
            lambda x: 1 if ('готов к переезду' in str(x).lower() 
                           and 'не готов к переезду' not in str(x).lower()) else 0)
        df['Ready_for_Trips'] = df[CITY_COLUMN].apply(
            lambda x: 1 if ('готов к командировкам' in str(x).lower() 
                           and 'не готов к командировкам' not in str(x).lower()) else 0)

        df['Is_Metropolitan'] = df[CITY_COLUMN].apply(self._is_metropolis)
        df['Is_Moscow'] = df[CITY_COLUMN].apply(self._is_moscow)
        df['Is_SPb'] = df[CITY_COLUMN].apply(self._is_spb)
        df['Is_CIS_City'] = df[CITY_COLUMN].apply(self._is_cis_city)

        df['Schedule_Type'] = df['График'].astype(
            str).apply(lambda x: x.split(',')[0].strip())
        df['Employment_Type'] = df['Занятость'].astype(
            str).apply(lambda x: x.split(',')[0].strip())

        df_encoded = pd.get_dummies(
            df, columns=['Schedule_Type', 'Employment_Type'], drop_first=True)

        bool_columns = df_encoded.select_dtypes(include=['bool']).columns
        df_encoded[bool_columns] = df_encoded[bool_columns].astype(int)

        moscow_count = df_encoded['Is_Moscow'].sum()
        spb_count = df_encoded['Is_SPb'].sum()
        logger.info(f"Москва: {moscow_count}, СПб: {spb_count} записей")

        return df_encoded
