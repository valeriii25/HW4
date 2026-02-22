"""Анализ должностей кандидатов."""

import logging

import pandas as pd

from base_handler import AbstractProcessor


logger = logging.getLogger(__name__)


GRADE_VOCABULARY = {
    4: ['lead', 'principal', 'главный', 'руководитель', 'директор',
        'начальник', 'head', 'team lead', 'тимлид', 'архитектор',
        'заведующий', 'управляющий'],
    3: ['senior', 'старший', 'ведущий', 'синьор', 'сеньор'],
    2: ['middle', 'миддл'],
    0: ['intern', 'стажёр', 'стажер', 'trainee', 'junior', 'младший', 
        'помощник', 'ассистент', 'начинающий'],
}

PROFESSION_TAXONOMY = [
    ('data_science', ['data scientist', 'ml ', 'machine learning',
                      'deep learning', 'нейросет', 'ml-инженер', 'искусственн']),
    ('devops', ['devops', 'sre', 'platform engineer', 'kubernetes', 
                'docker', 'ci/cd', 'infrastructure']),
    ('developer', ['программист', 'разработчик', 'developer', 'backend',
                   'frontend', 'fullstack', 'software engineer', 'python',
                   'java', 'javascript', 'golang', 'c++', 'c#', '1с', '1c',
                   'php', 'ruby', 'swift', 'kotlin', 'ios', 'android']),
    ('qa', ['тестировщик', 'qa', 'test', 'quality', 'автотест', 'sdet']),
    ('analyst', ['аналитик', 'analyst', 'bi ', 'бизнес-аналитик',
                 'системный аналитик', 'data analyst']),
    ('project_mgmt', ['project manager', 'pm ', 'менеджер проект',
                      'scrum', 'agile', 'product owner', 'продакт', 'pmo']),
    ('sysadmin', ['администратор', 'сисадмин', 'admin', 'linux',
                  'сетевой', 'network', 'инфраструктур']),
    ('security', ['безопасност', 'security', 'pentest', 'soc ', 'infosec']),
    ('design', ['дизайнер', 'designer', 'ui', 'ux', 'графический']),
    ('marketing', ['маркетолог', 'marketing', 'smm', 'seo', 'контент']),
    ('sales', ['продаж', 'sales', 'торговый', 'менеджер по работе с клиент']),
    ('hr', ['hr', 'рекрутер', 'кадр', 'recruiter', 'talent']),
    ('support', ['поддержк', 'support', 'helpdesk', 'service desk']),
    ('manager', ['менеджер', 'manager', 'координатор']),
    ('engineer', ['инженер', 'engineer', 'технолог', 'конструктор']),
]


class PositionAnalyzer(AbstractProcessor):
    """Анализ желаемой должности кандидата."""

    def _detect_grade(self, position_text: str) -> int:
        """Определяет грейд по тексту должности."""
        if pd.isna(position_text):
            return 1
            
        text_lower = str(position_text).lower()
        
        for grade in sorted(GRADE_VOCABULARY.keys(), reverse=True):
            for keyword in GRADE_VOCABULARY[grade]:
                if keyword in text_lower:
                    return grade
        return 1

    def _detect_profession(self, position_text: str) -> str:
        """Определяет профессиональную категорию по тексту должности."""
        if pd.isna(position_text):
            return 'unspecified'
            
        text_lower = str(position_text).lower()
        
        for category, keywords in PROFESSION_TAXONOMY:
            for keyword in keywords:
                if keyword in text_lower:
                    return category
        return 'unspecified'

    def _execute(self, df: pd.DataFrame) -> pd.DataFrame:
        """Выполняет анализ позиций."""
        logger.info("Анализ позиций и грейдов...")
        
        position_col = 'Ищет работу на должность:'
        
        df['Grade_Level'] = df[position_col].apply(self._detect_grade)
        df['Profession_Category'] = df[position_col].apply(self._detect_profession)
        
        df = pd.get_dummies(df, columns=['Profession_Category'], prefix='Prof')
        
        bool_cols = df.select_dtypes(include=['bool']).columns
        df[bool_cols] = df[bool_cols].astype(int)
        
        unique_grades = df['Grade_Level'].nunique()
        unique_profs = len([c for c in df.columns if c.startswith('Prof_')])
        logger.info(f"Распознано грейдов: {unique_grades}, профессий: {unique_profs}")
        
        return df
