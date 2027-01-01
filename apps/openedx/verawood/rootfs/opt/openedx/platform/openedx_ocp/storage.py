# SPDX-License-Identifier: AGPL-3.0-only
"""Files that must not be reachable by address alone."""
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.utils.deconstruct import deconstructible

from . import config

REPORTS_URL = "/private/grades/"


@deconstructible
class TaskStorage(FileSystemStorage):
    """Course exports and imports. Studio hands them out itself, after its own permission check."""
    def __init__(self):
        super().__init__(location=f"{config.PRIVATE_ROOT}/tasks", base_url=None)


@deconstructible
class ReportStorage(FileSystemStorage):
    """Grade reports and other reports of a course. Their address leads to openedx_ocp.reports, which checks who asks."""
    def __init__(self):
        super().__init__(location=f"{config.PRIVATE_ROOT}/grades", base_url=settings.LMS_ROOT_URL + REPORTS_URL)
