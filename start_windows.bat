@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\streamlit.exe" (
  echo The environment is not installed. Run setup_windows.ps1 first.
  pause
  exit /b 1
)
start "Atomic Workflow Hub" http://127.0.0.1:8501
"%~dp0.venv\Scripts\streamlit.exe" run "%~dp0app.py" --server.address 127.0.0.1 --server.port 8501 --browser.gatherUsageStats false
