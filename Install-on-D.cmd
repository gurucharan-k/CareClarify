@echo off
cd /d "%~dp0"
set "DEST=D:\# COLLEGE_prjcts\CareClarify"
if exist "%DEST%" (
 echo Destination already exists. No files changed.
 pause
 exit /b 1
)
mkdir "%DEST%" || exit /b 1
robocopy backend "%DEST%\backend" /E /XD __pycache__ chroma_db mongo_data /XF usage.jsonl
if errorlevel 8 goto failed
copy "Open.cmd" "%DEST%\" || goto failed
copy "README.md" "%DEST%\" || goto failed
start "" explorer.exe "%DEST%"
call "%DEST%\Open.cmd"
exit /b
:failed
echo Copy failed. Check the destination.
pause
