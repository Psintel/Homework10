"""Консольная точка входа пакета: python -m cookingcli и команда cooking-cli."""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from . import (
    CookingPipeline,
    Recipe,
    __version__,
    create_heater,
    create_marinator,
    create_slicer,
    log_calls,
)

DEFAULT_OUTPUT = Path("data") / "output.txt"

def write_log(level: str, message: str) -> None:
    """Дописывает строку в data/app.log: [дата время] [LEVEL] сообщение."""
    log_path = Path("data") / "app.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] [{level}] {message}\n"
    with log_path.open("a", encoding="utf-8") as log_file:
        log_file.write(line)

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog="cooking-cli",
        description="Обработка ингредиентов: нарезка, маринование, нагрев.",
        epilog=(
            "Примеры:\n"
            "  python main.py -i data/input.txt --mode process "
            "--thickness 5 --sauce soy --temperature 180\n"
            "  python main.py -i data/input.txt --mode analyze -v\n"
            "  python main.py -i data/input.txt --mode stats\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-i", "--input",
        required=True,
        help="путь к входному файлу (.txt — по ингредиенту на строку, "
             "или .json — список строк)",
    )
    parser.add_argument(
        "-o", "--output",
        default=str(DEFAULT_OUTPUT),
        help="путь к выходному файлу (по умолчанию: data/output.txt)",
    )
    parser.add_argument(
        "--thickness",
        type=float,
        default=None,
        help="толщина нарезки в мм (фабрика create_slicer)",
    )
    parser.add_argument(
        "--sauce",
        type=str,
        default=None,
        help="соус для маринования (фабрика create_marinator)",
    )
    parser.add_argument(
        "--temperature",
        type=int,
        default=None,
        help="температура нагрева в °C (фабрика create_heater)",
    )
    return parser.parse_args(argv)