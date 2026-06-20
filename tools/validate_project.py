#!/usr/bin/env python3
"""
Author: HAMAILI Ahmed-Imad

Local project validator for the monitoring stack.
It does not replace Prometheus or Docker runtime checks, but it catches broken
YAML, broken JSON and missing project files before the stack is started.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

import yaml

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_PATHS = [
    "docker-compose.yml",
    "prometheus/prometheus.yml",
    "prometheus/rules/alerts.yml",
    "prometheus/file_sd/http_targets.yml",
    "prometheus/file_sd/tcp_targets.yml",
    "blackbox/blackbox.yml",
    "alertmanager/alertmanager.yml",
    "grafana/provisioning/datasources/prometheus.yml",
    "grafana/provisioning/dashboards/dashboards.yml",
    "grafana/dashboards/network-monitoring-overview.json",
    "README.md",
]

YAML_FILES = [
    "docker-compose.yml",
    "prometheus/prometheus.yml",
    "prometheus/rules/alerts.yml",
    "prometheus/file_sd/http_targets.yml",
    "prometheus/file_sd/tcp_targets.yml",
    "blackbox/blackbox.yml",
    "alertmanager/alertmanager.yml",
    "grafana/provisioning/datasources/prometheus.yml",
    "grafana/provisioning/dashboards/dashboards.yml",
]

JSON_FILES = [
    "grafana/dashboards/network-monitoring-overview.json",
]


def fail(message: str) -> None:
    raise SystemExit(f"[FAILED] {message}")


def load_yaml(relative_path: str):
    path = ROOT / relative_path
    try:
        with path.open("r", encoding="utf-8") as file:
            return yaml.safe_load(file)
    except yaml.YAMLError as exc:
        fail(f"Invalid YAML in {relative_path}: {exc}")


def load_json(relative_path: str):
    path = ROOT / relative_path
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError as exc:
        fail(f"Invalid JSON in {relative_path}: {exc}")


def ensure_paths(paths: Iterable[str]) -> None:
    for relative_path in paths:
        if not (ROOT / relative_path).exists():
            fail(f"Missing required path: {relative_path}")


def validate_compose() -> None:
    compose = load_yaml("docker-compose.yml")
    services = compose.get("services", {}) if isinstance(compose, dict) else {}
    expected = {
        "prometheus",
        "grafana",
        "node-exporter",
        "cadvisor",
        "blackbox-exporter",
        "alertmanager",
    }
    missing = expected - set(services)
    if missing:
        fail(f"Missing Compose services: {', '.join(sorted(missing))}")


def validate_prometheus() -> None:
    prometheus = load_yaml("prometheus/prometheus.yml")
    jobs = {job.get("job_name") for job in prometheus.get("scrape_configs", [])}
    expected_jobs = {"prometheus", "node-exporter", "cadvisor", "blackbox-http", "blackbox-tcp"}
    missing_jobs = expected_jobs - jobs
    if missing_jobs:
        fail(f"Missing Prometheus scrape jobs: {', '.join(sorted(missing_jobs))}")

    rules = load_yaml("prometheus/rules/alerts.yml")
    if not rules or "groups" not in rules:
        fail("Prometheus alert rules file does not define any rule group")


def validate_targets() -> None:
    for target_file in ["prometheus/file_sd/http_targets.yml", "prometheus/file_sd/tcp_targets.yml"]:
        target_groups = load_yaml(target_file)
        if not isinstance(target_groups, list) or not target_groups:
            fail(f"{target_file} must contain at least one target group")
        for group in target_groups:
            if not group.get("targets"):
                fail(f"{target_file} contains a group without targets")


def validate_grafana_dashboard() -> None:
    dashboard = load_json("grafana/dashboards/network-monitoring-overview.json")
    if not dashboard.get("title"):
        fail("Grafana dashboard has no title")
    if len(dashboard.get("panels", [])) < 5:
        fail("Grafana dashboard should contain several panels")


def main() -> None:
    print("Network Monitoring Stack - local validation")
    print("Author: HAMAILI Ahmed-Imad")
    print()

    ensure_paths(REQUIRED_PATHS)
    print("[OK] Required files are present")

    for yaml_file in YAML_FILES:
        load_yaml(yaml_file)
    print("[OK] YAML files are valid")

    for json_file in JSON_FILES:
        load_json(json_file)
    print("[OK] JSON files are valid")

    validate_compose()
    print("[OK] Docker Compose services are complete")

    validate_prometheus()
    print("[OK] Prometheus jobs and alert rules are coherent")

    validate_targets()
    print("[OK] Blackbox target files contain active targets")

    validate_grafana_dashboard()
    print("[OK] Grafana dashboard JSON is readable")

    print()
    print("Static validation completed successfully.")
    print("Run 'docker compose up -d' on a Docker host to start the full stack.")


if __name__ == "__main__":
    main()
