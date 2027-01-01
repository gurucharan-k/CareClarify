@echo off
cd /d "%~dp0"
set "PY=D:\GenAIS52\TutorAI\backend\.venv\Scripts\python.exe"
if not exist "%PY%" if exist ".venv\Scripts\python.exe" set "PY=%CD%\.venv\Scripts\python.exe"
if not exist "%PY%" (
 python -m venv .venv || goto end
 ".venv\Scripts\python.exe" -m pip install -r backend\requirements.txt || goto end
 set "PY=%CD%\.venv\Scripts\python.exe"
)
"%PY%" -B backend\run.py
:end
pause
