@echo off
REM Author: HAMAILI Ahmed-Imad
REM Install the Python dependency used by the local validator.

cd /d "%~dp0\..\.."
python -m pip install -r requirements.txt
