"""Сервис для получения котировок валют."""

import logging
import xml.etree.ElementTree as ET
from typing import Dict

import requests

from .constants import CBR_API_ENDPOINT


logger = logging.getLogger(__name__)


class CurrencyService:
    """Сервис для получения котировок валют."""

    @staticmethod
    def fetch_rates() -> Dict[str, float]:
        """Возвращает словарь с актуальными курсами валют относительно рубля."""
        try:
            with requests.get(CBR_API_ENDPOINT, timeout=15) as r:
                r.raise_for_status()
                root = ET.fromstring(r.content)
        except Exception as e:
            logger.warning(f"Не удалось загрузить курсы валют: {e}.")
            return {}

        currency_map = {'RUB': 1.0, 'RUR': 1.0}

        for item in root.findall('Valute'):
            char_code = item.findtext('CharCode')
            nominal = float(item.findtext('Nominal'))
            value = float(item.findtext('Value').replace(',', '.'))
            if char_code and nominal > 0:
                currency_map[char_code] = value / nominal

        extra_rates = {
            'руб.': 1.0,
            'бел.руб.': currency_map.get('BYN', 29.5),
            'грн.': currency_map.get('UAH', 2.4),
            'сум': currency_map.get('UZS', 0.0075),
            'KGS': currency_map.get('KGS', 1.05),
            'AZN': currency_map.get('AZN', 53.0),
            'USD': currency_map.get('USD', 90.0),
            'EUR': currency_map.get('EUR', 100.0),
        }
        currency_map.update(extra_rates)
        return currency_map
