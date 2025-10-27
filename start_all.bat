@echo off
echo ================================
echo Starting Flask backend...
echo ================================
start cmd /k "python grill_server.py"
timeout /t 2

echo ================================
echo Starting frontend server on port 8000...
echo ================================
start cmd /k "python -m http.server 8000"
timeout /t 2

echo ================================
echo Opening frontend in your browser...
echo ================================
start http://127.0.0.1:8000/khumariyaan_grill_full.html

echo All servers started!
pause
