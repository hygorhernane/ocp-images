# SPDX-License-Identifier: AGPL-3.0-only
"""Runs once in every process, when Open edX is loaded."""
from django.apps import AppConfig, apps

from . import config


class OpenedxOcp(AppConfig):
    name = "openedx_ocp"
    verbose_name = "Settings of this image"

    def ready(self):
        # Studio's search signs passes for visitors with its key and asks Meilisearch for the key's ID first. A key that is
        # limited to some indexes may not ask that any more (Meilisearch 1.60), so the ID comes from the settings.
        uid = config.search_key_uid()
        if uid and apps.is_installed("openedx.core.djangoapps.content.search"):   # Studio only
            from openedx.core.djangoapps.content.search import api
            api._MEILI_API_KEY_UID = uid   # noqa: SLF001
