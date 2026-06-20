@echo off
REM Author: HAMAILI Ahmed-Imad
REM Stop the monitoring stack without deleting persisted volumes.

cd /d "%~dp0\..\.."
docker compose down
