#!/usr/bin/env bash
set -e

echo "=== 1. Справка ==="
python main.py --help

echo "=== 2. Режим process со всеми фильтрами ==="
python main.py -i data/input.txt -o data/output.txt --mode process \
  --thickness 5 --sauce soy --temperature 180
cat data/output.txt

echo "=== 3. Режим process без фильтров (предупреждение) ==="
python main.py -i data/input.txt --mode process

echo "=== 4. Режим analyze с подробным выводом ==="
python main.py -i data/input.txt --mode analyze --thickness 3 -v

echo "=== 5. Режим stats ==="
python main.py -i data/input.txt --mode stats

echo "=== 6. Тесты ==="
python -m unittest discover tests -v

echo "=== 7. После pip install -e . доступна команда cooking-cli ==="
cooking-cli -i data/input.txt -o data/output.txt --mode stats
