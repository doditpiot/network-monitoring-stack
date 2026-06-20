@echo off
REM Author: HAMAILI Ahmed-Imad
REM Start the monitoring stack with Docker Compose.

cd /d "%~dp0\..\.."
docker compose up -d

echo.
echo Stack started.
echo Grafana:      http://localhost:3000
echo Prometheus:   http://localhost:9090
echo Alertmanager: http://localhost:9093
