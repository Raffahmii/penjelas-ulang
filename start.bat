@echo off
REM Jalankan Penjelas Ulang di PC (Windows). Klik dua kali file ini.
cd /d "%~dp0"
if not exist .env (
  echo File .env belum ada. Salin .env.example jadi .env lalu isi GEMINI_API_KEY.
  pause
  exit /b 1
)
python -m pip install -q -r requirements.txt
start "" http://127.0.0.1:8000
python -m uvicorn server:app --host 127.0.0.1 --port 8000
pause
