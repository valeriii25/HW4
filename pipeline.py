"""Фабрика для сборки пайплайна обработки данных."""

from base_handler import AbstractProcessor
from handlers import (
    DataFrameCleaner,
    SalaryNormalizer,
    CandidateProfileExtractor,
    ProfessionalBackgroundParser,
    PositionAnalyzer,
    FeatureEngineer,
    FeatureInteractionBuilder,
    DataSelector,
    StandardizationProcessor
)


def build_pipeline() -> AbstractProcessor:
    """
    Фабричный метод для сборки цепи обязанностей.

    Вернет:
        Первый обработчик в цепочке.
    """
    cleaner = DataFrameCleaner()

    (cleaner
     .set_successor(SalaryNormalizer())
     .set_successor(CandidateProfileExtractor())
     .set_successor(ProfessionalBackgroundParser())
     .set_successor(PositionAnalyzer())
     .set_successor(FeatureEngineer())
     .set_successor(FeatureInteractionBuilder())
     .set_successor(DataSelector())
     .set_successor(StandardizationProcessor()))

    return cleaner
