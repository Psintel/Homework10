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

def load_data(path: Path) -> list[str]:
    """Читает ингредиенты из файла .txt (по строке) или .json (список строк)."""
    if not path.exists():
        raise FileNotFoundError(f"Входной файл не найден: {path}")
    if path.is_dir():
        raise IsADirectoryError(f"Путь указывает на папку, а не на файл: {path}")
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        return []
    if path.suffix.lower() == ".json":
        data = json.loads(text)
        if not isinstance(data, list) or not all(
            isinstance(item, str) for item in data
        ):
            raise ValueError(
                "JSON должен быть списком строк, например: "
                '["chicken", "beef"]'
            )
        return data
    return [line.strip() for line in text.splitlines() if line.strip()]


def save_data(path: Path, lines: list[str]) -> None:
    """Записывает строки в выходной файл, создавая папку при необходимости."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() == ".json":
        path.write_text(
            json.dumps(lines, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    else:
        path.write_text("\n".join(lines) + ("\n" if lines else ""),
                        encoding="utf-8")


def build_operations(args: argparse.Namespace) -> list:
    """Собирает цепочку операций из фабрик по аргументам CLI."""
    operations = []
    if args.thickness is not None:
        operations.append(create_slicer(args.thickness))
    if args.sauce is not None:
        operations.append(create_marinator(args.sauce))
    if args.temperature is not None:
        operations.append(create_heater(args.temperature))
    if args.verbose:
        operations = [log_calls(op) for op in operations]
    return operations

def main(argv: list[str] | None = None) -> int:
    """Точка входа: связывает аргументы, файлы и режимы. Возвращает код выхода."""
    args = parse_args(argv)
    input_path = Path(args.input)
    output_path = Path(args.output)

    write_log("INFO", f"Запуск cooking-cli v{__version__}")
    write_log(
        "INFO",
        f"Аргументы: input={input_path}, output={output_path}, "
        f"mode={args.mode}, verbose={args.verbose}, "
        f"thickness={args.thickness}, sauce={args.sauce}, "
        f"temperature={args.temperature}",
    )

    try:
        data = load_data(input_path)
    except FileNotFoundError as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        write_log("ERROR", str(exc))
        return 1
    except IsADirectoryError as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        write_log("ERROR", str(exc))
        return 1
    except PermissionError as exc:
        print(f"Ошибка: нет прав на чтение файла: {exc}", file=sys.stderr)
        write_log("ERROR", f"Нет прав на чтение: {exc}")
        return 1
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"Ошибка формата входного файла: {exc}", file=sys.stderr)
        write_log("ERROR", f"Битый формат входного файла: {exc}")
        return 3

    write_log("INFO", f"Загружен файл: {input_path} ({len(data)} ингредиентов)")
    if not data:
        print("Предупреждение: входной файл пустой, работаю с пустыми данными")
        write_log("WARNING", "Входной файл пустой")

    write_log("INFO", f"Сохранено в файл: {output_path}")
    write_log("INFO", "Завершение работы")
    return 0