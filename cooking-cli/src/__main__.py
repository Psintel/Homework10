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