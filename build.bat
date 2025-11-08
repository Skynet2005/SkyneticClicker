@echo off
echo Installing required packages...
pip install pyinstaller
pip install keyboard
pip install pywin32

echo Creating executable...
pyinstaller --onefile --windowed --add-data "C:\Windows\System32\downlevel\api-ms-win-core-path-l1-1-0.dll;." auto_clicker.py

echo Build complete. Executable is in the 'dist' folder.
pause