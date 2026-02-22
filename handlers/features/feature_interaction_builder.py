"""Конструирование интерактивных признаков."""

import logging

import pandas as pd

from base_handler import AbstractProcessor


logger = logging.getLogger(__name__)


class FeatureInteractionBuilder(AbstractProcessor):
    """Конструирование взаимодействий и нелинейных признаков."""

    def _execute(self, df: pd.DataFrame) -> pd.DataFrame:
        """Выполняет создание интерактивных признаков."""
        logger.info("Создание интерактивных признаков...")
        
        if 'Experience_Total_Months' in df.columns:
            df['Experience_Years'] = df['Experience_Total_Months'] / 12.0
            df['Experience_Squared'] = df['Experience_Total_Months'] ** 2
        
        if 'Age' in df.columns:
            df['Age_Squared'] = df['Age'] ** 2
        
        if 'Age' in df.columns and 'Experience_Total_Months' in df.columns:
            df['Age_Experience_Ratio'] = df['Age'] / (
                df['Experience_Total_Months'] / 12.0 + 1.0)
        
        if 'Grade_Level' in df.columns:
            if 'Is_Moscow' in df.columns:
                df['Grade_Moscow_Interaction'] = df['Grade_Level'] * df['Is_Moscow']
            if 'Is_SPb' in df.columns:
                df['Grade_SPb_Interaction'] = df['Grade_Level'] * df['Is_SPb']
        
        if 'Education_Code' in df.columns and 'Grade_Level' in df.columns:
            df['Education_Grade_Product'] = df['Education_Code'] * df['Grade_Level']
        
        new_features = [c for c in df.columns if any(
            x in c for x in ['_Squared', '_Ratio', '_Interaction', '_Product', '_Years']
        )]
        logger.info(f"Создано {len(new_features)} интерактивных признаков")
        
        return df
