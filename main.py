"""CLI-утилита cooking-cli: обработка ингредиентов из ЛР № 8.

Точка входа для запуска без установки: python main.py ...
Вся логика CLI и обработки живёт в пакете cookingcli
(cookingcli/__main__.py), здесь только подключение пути и вызов main().
После `pip install -e .` утилита доступна как команда cooking-cli.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from cookingcli.__main__ import main

__version__ = "1.0.0"

if __name__ == "__main__":
    sys.exit(main())