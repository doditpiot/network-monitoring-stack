@echo off
REM Author: HAMAILI Ahmed-Imad
REM Validate project files before starting Docker containers.

cd /d "%~dp0\..\.."
python tools\validate_project.py
