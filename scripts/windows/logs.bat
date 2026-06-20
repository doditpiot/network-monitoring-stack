@echo off
REM Author: HAMAILI Ahmed-Imad
REM Follow logs for the main monitoring services.

cd /d "%~dp0\..\.."
docker compose logs -f prometheus grafana blackbox-exporter alertmanager
