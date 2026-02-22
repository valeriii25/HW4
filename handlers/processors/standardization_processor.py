"""Стандартизация данных."""

import logging
from typing import Tuple

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

from base_handler import AbstractProcessor


logger = logging.getLogger(__name__)


class StandardizationProcessor(AbstractProcessor):
    """Разделение на X/y и стандартизация признаков."""

    def _execute(self, df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """Выполняет стандартизацию данных."""
        logger.info("Масштабирование данных...")
        target_variable = 'Salary_RUB'

        if target_variable not in df.columns:
            raise ValueError(
                f"Целевая колонка {target_variable} отсутствует в данных.")

        x_frame = df.drop(columns=[target_variable])
        y_series = df[target_variable]

        scaler = StandardScaler()
        x_processed = scaler.fit_transform(x_frame)
        y_processed = np.log1p(y_series.to_numpy())

        return x_processed, y_processed
