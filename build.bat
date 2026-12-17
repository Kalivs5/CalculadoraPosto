@echo off
python -m pip install --upgrade pyinstaller
python -m PyInstaller --onefile --noconsole --name="CalculadoraPosto" calculadora.py
echo.
echo Build concluido! Executavel em dist\CalculadoraPosto.exe
pause