@echo off
REM Jalankan Penjelas Ulang di PC supaya bisa dibuka dari HP di WiFi yang sama.
REM Catatan: mikrofon HP TIDAK jalan lewat alamat http ini (browser butuh https). Teks dan Upload audio jalan.
cd /d "%~dp0"
if not exist .env (
  echo File .env belum ada. Salin .env.example jadi .env lalu isi GEMINI_API_KEY.
  echo Disarankan isi APP_PASSWORD juga, karena siapa pun di WiFi yang sama bisa membuka alamat ini.
  pause
  exit /b 1
)
python -m pip install -q -r requirements.txt
echo.
echo ===== Cari baris "IPv4 Address" di bawah, itu alamat PC lu =====
ipconfig | findstr /i "IPv4"
echo.
echo Di HP (WiFi yang sama dengan PC), buka di browser:  http://ALAMAT-IPV4-DI-ATAS:8000
echo Kalau Windows menampilkan peringatan Firewall, pilih "Allow" untuk jaringan Private.
echo.
python -m uvicorn server:app --host 0.0.0.0 --port 8000
pause
