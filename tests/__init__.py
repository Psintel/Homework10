"""Тесты пакета cookingcli.

Добавляет src/ в sys.path, чтобы тесты запускались из корня
командой: python -m unittest discover tests -v
"""

import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parent.parent / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))