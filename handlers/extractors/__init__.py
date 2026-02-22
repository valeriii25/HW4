"""Пакет extractors с извлекателями данных."""

from .candidate_profile_extractor import CandidateProfileExtractor
from .professional_background_parser import ProfessionalBackgroundParser

__all__ = ["CandidateProfileExtractor", "ProfessionalBackgroundParser"]
