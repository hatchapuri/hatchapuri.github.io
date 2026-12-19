# ОС: 30 практических задач и 60 теоретических вопросов

Сайт с решениями практических задач по дисциплине «Операционные системы»:
условие, пошаговое решение и программа на Python для каждой задачи.
Программы запускаются прямо в браузере (Pyodide) или на компьютере (`OS-Praktika.exe` / `python menu.py`).

## Структура

- `zadachi/` — 30 программ (`zadacha_XX_*.py`) и меню `menu.py`. Только стандартная библиотека Python 3.8+.
- `teoriya/` — ответы на 60 экзаменационных вопросов (Markdown: `# тема`, `## N. вопрос`).
- `package/` — `README.txt` и `run.bat`, которые кладутся в архив.
- `docs/` — сайт (GitHub Pages публикует эту папку).
- `build.py` — прогоняет все задачи, собирает `docs/data.js`, `.exe` и архивы.

## Сборка

```powershell
python -m venv .build-venv
.build-venv\Scripts\python -m pip install pyinstaller
python -X utf8 build.py            # всё, включая OS-Praktika.exe
python -X utf8 build.py --no-exe   # только сайт и архивы (exe из dist/)
```
