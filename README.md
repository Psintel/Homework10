# cooking-cli

[![tests](https://github.com/Psintel/Homework10/actions/workflows/tests.yml/badge.svg)](https://github.com/Psintel/Homework10/actions/workflows/tests.yml)


CLI-утилита для обработки списка ингредиентов: нарезка, маринование и нагрев
через фабрики-замыкания и конвейер операций (на базе ЛР № 8). Работает с
файлами `.txt`/`.json`, пишет журнал `cooking-cli/data/app.log`, возвращает понятные коды
выхода.

**Репозиторий:** https://github.com/Psintel/Homework10

## 2. Вариант ЛР № 8 и предметная область

- **Вариант ЛР № 8:** `13`
- **Предметная область:** ингредиенты / рецепты.
- **Тип данных на входе:** `list[str]` — плоский список строк-ингредиентов.
- **Набор преобразований (из Задания 1 ЛР № 8):** нарезка
  (`create_slicer(thickness)`), маринование (`create_marinator(sauce)`),
  нагрев (`create_heater(temperature)`) — они же стали аргументами CLI.

## 3. Обоснование формата входных данных

Данные варианта Closure_3 — плоский список строк (`list[str]`), поэтому выбран
формат `.txt` (по ингредиенту на строку); для совместимости поддержан и `.json`
со списком строк.

## 4. Структура проекта

```
├── cooking-cli
│   ├── data
│   │   ├── app.log
│   │   ├── input.txt
│   │   └── output.txt
│   ├── examples
│   │   └── demo_usage.sh
│   ├── LICENSE
│   ├── main.py
│   ├── pyproject.toml
│   ├── README.md
│   ├── src
│   │   ├── cookingcli
│   │   │   ├── analyzers
│   │   │   │   ├── analyzer.py
│   │   │   │   └── __init__.py
│   │   │   ├── decorators
│   │   │   │   ├── __init__.py
│   │   │   │   └── tools.py
│   │   │   ├── factories
│   │   │   │   ├── __init__.py
│   │   │   │   └── transformers.py
│   │   │   ├── __init__.py
│   │   │   ├── __main__.py
│   │   │   └── pipeline
│   │   │       ├── __init__.py
│   │   │       └── processor.py
│   │   └── cooking_cli.egg-info
│   │       ├── dependency_links.txt
│   │       ├── entry_points.txt
│   │       ├── PKG-INFO
│   │       ├── SOURCES.txt
│   │       └── top_level.txt
│   └── tests
│       ├── __init__.py
│       ├── test_analyzers.py
│       ├── test_decorators.py
│       ├── test_factories.py
│       └── test_pipeline.py
└── Report

12 directories, 29 files
```

## 5. Установка / требования к Python

- **Python 3.10+**, внешних зависимостей нет (`requirements.txt` содержит только
  комментарий).
- Запуск **без установки** — из корня проекта:

```bash
python main.py --help
```

- **С установкой** (даёт команду `cooking-cli` и импорт `cookingcli` из любой
  папки — бонус Б1):

```bash
pip install -e .
cooking-cli --help
```

## 6. Примеры запуска

```bash
# 1. Справка по всем аргументам
python main.py --help

# 2. Режим process: нарезка 5 мм + маринование в soy + нагрев 180 °C
python main.py -i data/input.txt -o data/output.txt --mode process \
  --thickness 5 --sauce soy --temperature 180

# 3. Режим analyze: история операций и размер рецепта, подробный вывод
python main.py -i data/input.txt --mode analyze --thickness 3 -v

# 4. Режим stats: сводная статистика по ингредиентам
python main.py -i data/input.txt --mode stats

# 5. Без фильтров — предупреждение и возврат данных без изменений
python main.py -i data/input.txt --mode process

# 6. Входной файл .json (список строк)
python main.py -i data/input.json -o data/output.json --sauce bbq
```

После `pip install -e .` те же команды доступны как `cooking-cli ...`.

**Режим `stats` выводит 5 показателей:** всего ингредиентов, уникальных,
самый короткий, самый длинный, средняя длина названия.

**Флаг `-v/--verbose`** оборачивает операции конвейера в декоратор ЛР № 8
`@log_calls` и печатает имя, аргументы и результат каждого шага.

## 7. Формат входного файла

`cooking-cli/data/input.txt` — по одному ингредиенту на строку (`.txt` выбран, потому что
данные — плоский список строк; `.json` — список строк `["chicken", "beef"]`):

```text
chicken
beef
potato
carrot
onion
tomato
garlic
pepper
```

## 8. Таблица аргументов CLI

| Аргумент | Короткий | Тип | Обязательный | По умолчанию | Назначение |
|----------|----------|-----|--------------|--------------|------------|
| `--input` | `-i` | `str` | да | — | путь к входному файлу (`.txt`/`.json`) |
| `--output` | `-o` | `str` | нет | `cooking-cli/data/output.txt` | путь к выходному файлу |
| `--mode` | `-m` | `choices: process\|analyze\|stats` | нет | `process` | режим работы |
| `--verbose` | `-v` | флаг | нет | `False` | подробный вывод шагов (`@log_calls`) |
| `--thickness` | — | `float` | нет | `None` | толщина нарезки, мм (`create_slicer`) |
| `--sauce` | — | `str` | нет | `None` | соус для маринования (`create_marinator`) |
| `--temperature` | — | `int` | нет | `None` | температура нагрева, °C (`create_heater`) |
| `--help` | `-h` | — | — | — | справка (argparse) |

Специфичные аргументы `--thickness`, `--sauce`, `--temperature` соответствуют
параметрам фабрик Задания 1 ЛР № 8. Не заданный фильтр не добавляется в
конвейер; если не задан ни один — выводится предупреждение и данные
возвращаются без изменений.

**Коды выхода:** `0` — успех (в том числе пустой вход + предупреждение);
`1` — файл не найден / это папка / нет прав на чтение; `2` — нет прав на
запись (или ошибка записи); `3` — битый формат входного файла.

**Журнал:** `cooking-cli/data/app.log`, режим дозаписи, формат
`[YYYY-MM-DD HH:MM:SS] [LEVEL] сообщение` (INFO/WARNING/ERROR).

## 9. Как запустить тесты

Из корня проекта:

```bash
python -m unittest discover tests -v
```

Ожидаемый результат: `Ran 17 tests ... OK` (5 тестов фабрик, 4 — декораторов,
4 — анализатора `Recipe`, 4 — конвейера `CookingPipeline`).

## 10. Автор, группа

- **Автор:** _ФИО студента — замените перед сдачей_
- **Группа:** _номер группы — замените перед сдачей_
- **Репозиторий:** https://github.com/USERNAME/cooking-cli

Лицензия: MIT (см. `LICENSE`).
