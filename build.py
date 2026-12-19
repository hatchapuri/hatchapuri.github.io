"""Собирает сайт в папку docs/:
  * прогоняет все задачи и сохраняет их вывод,
  * пишет docs/data.js (условия, код, вывод, ответы на теорию),
  * собирает teoriya.html (все ответы одной страницей, для печати),
  * собирает OS-Praktika.exe (PyInstaller) и архивы для скачивания.

Запуск:  python build.py          — всё, включая .exe
         python build.py --no-exe — без пересборки .exe (берётся готовый из dist/)
"""
import ast
import html
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "zadachi"
THEORY = ROOT / "teoriya"
SITE = ROOT / "docs"
FILES = SITE / "files"
PACKAGE = ROOT / "package"
VENV_PY = ROOT / ".build-venv" / "Scripts" / "python.exe"
EXE_NAME = "OS-Praktika.exe"


def read_meta(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    meta = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in ("TITLE", "TOPIC", "CONDITION", "THREADS"):
                meta[name] = ast.literal_eval(node.value)
    return meta


def run_task(path):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    result = subprocess.run([sys.executable, "-X", "utf8", path.name], cwd=path.parent, env=env,
                            capture_output=True, text=True, encoding="utf-8", timeout=60)
    if result.returncode != 0:
        raise SystemExit(f"{path.name} упал:\n{result.stderr}")
    return result.stdout


def build_exe():
    modules = [p.stem for p in sorted(SRC.glob("zadacha_*.py"))]
    cmd = [str(VENV_PY), "-m", "PyInstaller", "--onefile", "--console", "--noconfirm",
           "--name", EXE_NAME[:-4], "--paths", str(SRC),
           "--distpath", str(ROOT / "dist"), "--workpath", str(ROOT / "build"),
           "--specpath", str(ROOT / "build")]
    for m in modules:
        cmd += ["--hidden-import", m]
    cmd.append(str(SRC / "menu.py"))
    subprocess.run(cmd, check=True)


# ---------- теория: маленький конвертер Markdown -> HTML ----------
LIST_ITEM = re.compile(r"(- |\d+\. )")


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", s)


def md_to_html(text):
    """Поддерживает: абзацы, списки (один уровень вложенности), таблицы, блоки ``` ."""
    lines, out, i = text.split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("```"):
            j = i + 1
            while lines[j].strip() != "```":
                j += 1
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j]), quote=False) + "</pre>")
            i = j + 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append(f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif LIST_ITEM.match(line):
            tag = "ol" if line[0].isdigit() else "ul"
            items = []
            while i < len(lines) and lines[i].strip():
                l = lines[i]
                if re.match(r"\s{2,}- ", l):
                    items[-1][1].append(l.strip()[2:])
                elif LIST_ITEM.match(l):
                    items.append([LIST_ITEM.sub("", l, count=1), []])
                else:
                    items[-1][0] += " " + l.strip()
                i += 1
            lis = ""
            for txt, sub in items:
                inner = "".join(f"<li>{inline(s)}</li>" for s in sub)
                lis += f"<li>{inline(txt)}" + (f"<ul>{inner}</ul>" if sub else "") + "</li>"
            out.append(f"<{tag}>{lis}</{tag}>")
        else:
            buf = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("```", "|")) \
                    and not LIST_ITEM.match(lines[i]):
                buf.append(lines[i].strip())
                i += 1
            out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


def read_theory():
    questions, topic = [], ""
    for path in sorted(THEORY.glob("*.md")):
        current = None
        for line in path.read_text(encoding="utf-8").split("\n"):
            if line.startswith("# "):
                topic = line[2:].strip()
            elif line.startswith("## "):
                m = re.match(r"## (\d+)\. (.+)", line)
                current = {"n": int(m.group(1)), "topic": topic, "q": m.group(2).strip(), "md": []}
                questions.append(current)
            elif current is not None:
                current["md"].append(line)
    for q in questions:
        q["html"] = md_to_html("\n".join(q.pop("md")).strip())
    numbers = [q["n"] for q in questions]
    assert numbers == list(range(1, 61)), numbers
    return questions


PRINT_CSS = """body{font:16px/1.55 system-ui,"Segoe UI",sans-serif;max-width:860px;margin:0 auto;padding:24px;color:#111}
h1{font-size:30px;margin:0 0 8px}h2{font-size:19px;margin:36px 0 10px;padding-top:14px;border-top:2px solid #111}
h3{font-size:14px;color:#666;margin:32px 0 0}pre{background:#f2f2ef;padding:12px;overflow-x:auto;font:13px/1.45 Consolas,monospace}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid #bbb;padding:5px 7px;text-align:left;vertical-align:top}
th{background:#eee}.scroll{overflow-x:auto}code{font-family:Consolas,monospace;font-size:.92em}
.toc{columns:2;font-size:14px}.toc a{color:#111}@media print{h2{break-after:avoid}pre,table{break-inside:avoid}}"""


def theory_page(questions):
    toc = "".join(f'<div><a href="#q{q["n"]}">{q["n"]}. {html.escape(q["q"])}</a></div>' for q in questions)
    body, topic = "", None
    for q in questions:
        if q["topic"] != topic:
            topic = q["topic"]
            body += f"<h3>{html.escape(topic)}</h3>"
        body += f'<h2 id="q{q["n"]}">{q["n"]}. {html.escape(q["q"])}</h2>{q["html"]}'
    return (f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f"<title>ОС: ответы на 60 экзаменационных вопросов</title><style>{PRINT_CSS}</style></head><body>"
            f"<h1>Операционные системы: ответы на 60 экзаменационных вопросов</h1>"
            f"<p>Для печати: Ctrl+P → «Сохранить как PDF».</p><div class=\"toc\">{toc}</div>{body}</body></html>")


def crlf(text):
    return text.replace("\r\n", "\n").replace("\n", "\r\n")


def main():
    tasks_py = sorted(SRC.glob("zadacha_*.py"))
    assert len(tasks_py) == 30, len(tasks_py)

    if "--no-exe" not in sys.argv:
        build_exe()
    exe = ROOT / "dist" / EXE_NAME
    assert exe.exists(), "нет dist/OS-Praktika.exe — запустите без --no-exe"

    if SITE.joinpath("files").exists():
        shutil.rmtree(FILES)
    (FILES / "py").mkdir(parents=True)

    tasks = []
    for i, path in enumerate(tasks_py, 1):
        meta = read_meta(path)
        print(f"  запуск {path.name}")
        output = run_task(path)
        shutil.copy(path, FILES / "py" / path.name)
        tasks.append({
            "n": i,
            "title": meta["TITLE"],
            "topic": meta["TOPIC"],
            "condition": meta["CONDITION"],
            "threads": meta.get("THREADS", False),
            "file": path.name,
            "code": path.read_text(encoding="utf-8"),
            "output": output,
        })

    readme = crlf("\ufeff" + (PACKAGE / "README.txt").read_text(encoding="utf-8"))
    run_bat = crlf((PACKAGE / "run.bat").read_text(encoding="utf-8"))

    def add_sources(z, prefix):
        for p in tasks_py + [SRC / "menu.py"]:
            z.write(p, prefix + p.name)
        z.writestr(prefix + "run.bat", run_bat)

    theory = read_theory()
    theory_html = theory_page(theory)
    (FILES / "teoriya.html").write_text(theory_html, encoding="utf-8")

    full_zip = FILES / "OS-Praktika.zip"
    with zipfile.ZipFile(full_zip, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(exe, "OS-Praktika/" + EXE_NAME)
        z.writestr("OS-Praktika/README.txt", readme)
        z.writestr("OS-Praktika/teoriya.html", theory_html)
        add_sources(z, "OS-Praktika/python/")

    py_zip = FILES / "OS-Praktika-python.zip"
    with zipfile.ZipFile(py_zip, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("OS-Praktika-python/README.txt", readme)
        z.writestr("OS-Praktika-python/teoriya.html", theory_html)
        add_sources(z, "OS-Praktika-python/")

    build = {"zip": full_zip.stat().st_size, "pyzip": py_zip.stat().st_size}
    data = "window.TASKS = " + json.dumps(tasks, ensure_ascii=False) + ";\n" + \
           "window.THEORY = " + json.dumps(theory, ensure_ascii=False) + ";\n" + \
           "window.BUILD = " + json.dumps(build) + ";\n"
    (SITE / "data.js").write_text(data, encoding="utf-8")
    print(f"Готово: {len(tasks)} задач, {len(theory)} вопросов, "
          f"ZIP {build['zip'] // 1024} КБ, python-ZIP {build['pyzip'] // 1024} КБ")


if __name__ == "__main__":
    main()
