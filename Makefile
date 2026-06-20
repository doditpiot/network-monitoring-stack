# Author: HAMAILI Ahmed-Imad
# Convenience commands for the monitoring stack.

.PHONY: validate start stop restart logs clean

validate:
	python tools/validate_project.py

start:
	docker compose up -d

stop:
	docker compose down

restart:
	docker compose restart

logs:
	docker compose logs -f

clean:
	docker compose down -v
