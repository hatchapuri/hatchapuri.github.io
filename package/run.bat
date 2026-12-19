@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
    py -3 menu.py
    goto :end
)
python --version >nul 2>nul
if not errorlevel 1 (
    python menu.py
    goto :end
)
echo Python не найден.
echo Запустите OS-Praktika.exe из папки уровнем выше - ему Python не нужен.
echo Или установите Python: https://www.python.org/downloads/
echo (при установке отметьте "Add python.exe to PATH").
:end
pause
