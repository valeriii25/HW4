"""CLI для запуска обработки данных."""

import argparse
import logging
import sys

import numpy as np
import pandas as pd

from pipeline import build_pipeline


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

OUTPUT_X = "x_data.npy"
OUTPUT_Y = "y_data.npy"


def parse_arguments() -> argparse.Namespace:
    """Парсит аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="HH Resume Data Processor — препроцессинг резюме HeadHunter",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "input_path",
        type=str,
        help="Путь к исходному CSV файлу")
    return parser.parse_args()


def process_file(input_file: str) -> None:
    """Обрабатывает файл и сохраняет результаты."""
    logger.info(f"Чтение файла: {input_file}")
    raw_data = pd.read_csv(input_file)
    logger.info(f"Загружено записей: {len(raw_data):,}")

    pipeline = build_pipeline()
    x_data, y_data = pipeline.process(raw_data)

    np.save(OUTPUT_X, x_data)
    np.save(OUTPUT_Y, y_data)

    logger.info("=" * 50)
    logger.info("Обработка успешно завершена!")
    logger.info(f"  Признаков:  {x_data.shape[1]}")
    logger.info(f"  Примеров:   {x_data.shape[0]:,}")
    logger.info("  Целевая:    Salary_RUB")
    logger.info("=" * 50)
    logger.info(f"Сохранено: {OUTPUT_X}, {OUTPUT_Y}")


def main() -> None:
    """Точка входа CLI."""
    args = parse_arguments()

    try:
        process_file(args.input_path)
    except FileNotFoundError:
        logger.error(f"Файл не найден: {args.input_path}")
        sys.exit(1)
    except Exception as e:
        logger.critical(f"Критическая ошибка выполнения: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
