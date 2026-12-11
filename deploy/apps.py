"""Entrypoint for deploying the apps: the lineage dashboard and the tune service.

    uv run flyte --config .flyte/config.yaml deploy deploy/apps.py lineage_app_env
    uv run flyte --config .flyte/config.yaml deploy deploy/apps.py tune_service_env
"""

from resource_tuner.lineage_app import lineage_app_env  # noqa: F401
from resource_tuner.tune_service import tune_service_env  # noqa: F401
