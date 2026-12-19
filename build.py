"""Собирает сайт в папку docs/:
  * прогоняет все задачи и сохраняет их вывод,
  * пишет docs/data.js (условия, код, вывод),
  * собирает OS-Praktika.exe (PyInstaller) и архивы для скачивания.

Запуск:  python build.py          — всё, включая .exe
         python build.py --no-exe — без пересборки .exe (берётся готовый из dist/)
"""
import ast
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "zadachi"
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

    full_zip = FILES / "OS-Praktika.zip"
    with zipfile.ZipFile(full_zip, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(exe, "OS-Praktika/" + EXE_NAME)
        z.writestr("OS-Praktika/README.txt", readme)
        add_sources(z, "OS-Praktika/python/")

    py_zip = FILES / "OS-Praktika-python.zip"
    with zipfile.ZipFile(py_zip, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("OS-Praktika-python/README.txt", readme)
        add_sources(z, "OS-Praktika-python/")

    build = {"zip": full_zip.stat().st_size, "pyzip": py_zip.stat().st_size}
    data = "window.TASKS = " + json.dumps(tasks, ensure_ascii=False) + ";\n" + \
           "window.BUILD = " + json.dumps(build) + ";\n"
    (SITE / "data.js").write_text(data, encoding="utf-8")
    print(f"Готово: {len(tasks)} задач, ZIP {build['zip'] // 1024} КБ, python-ZIP {build['pyzip'] // 1024} КБ")


if __name__ == "__main__":
    main()
