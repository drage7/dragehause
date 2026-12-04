@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Аптечный склад

rem Открываем папку проекта в VS Code (если он установлен)
where code >nul 2>nul && call code "%~dp0"

rem Создаём виртуальное окружение при первом запуске
if not exist venv\Scripts\python.exe (
    echo Создаю виртуальное окружение...
    py -3 -m venv venv 2>nul || python -m venv venv
)
if not exist venv\Scripts\python.exe (
    echo.
    echo Python не найден. Установите Python 3.12 с python.org
    echo и при установке отметьте галочку "Add python.exe to PATH".
    pause
    exit /b 1
)

echo Устанавливаю зависимости...
venv\Scripts\python.exe -m pip install -q --disable-pip-version-check -r requirements.txt
venv\Scripts\python.exe manage.py migrate
rem Демо-данные добавляются, только если база пустая
venv\Scripts\python.exe manage.py seed_demo

echo.
echo ============================================================
echo  Сайт: http://localhost:8000/
echo  Кладовщик:  kladovshik   / kladovshik123
echo  Заведующий: zaveduyushiy / zaveduyushiy123
echo  Админка:    http://localhost:8000/admin/  admin / admin12345
echo  Чтобы остановить сервер, закройте это окно.
echo ============================================================
echo.
rem Через 3 секунды (когда сервер запустится) откроем сайт в браузере
start "" /min cmd /c "timeout /t 3 /nobreak >nul & start "" http://localhost:8000/"
venv\Scripts\python.exe manage.py runserver
pause
