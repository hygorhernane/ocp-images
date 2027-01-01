# SPDX-License-Identifier: AGPL-3.0-only
"""Gives a course's reports only to people who may see them: its instructors and data researchers, and the site's staff."""
import hashlib
import posixpath
from urllib.parse import unquote

from django.core.exceptions import SuspiciousOperation
from django.http import FileResponse, HttpResponse, HttpResponseNotFound

from .storage import REPORTS_URL, ReportStorage

ROLES = ("instructor", "staff", "data_researcher")


class CourseReports:
    """Answers addresses under /private/grades/ and lets every other request through."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not request.path.startswith(REPORTS_URL):
            return self.get_response(request)
        name = posixpath.normpath(unquote(request.path[len(REPORTS_URL):]))
        folder = name.split("/")[0]
        if request.method not in ("GET", "HEAD") or not self.allowed(getattr(request, "user", None), folder):
            return HttpResponse("You have no access to this report.\n", status=403, content_type="text/plain")
        storage = ReportStorage()
        try:
            if "/" not in name or not storage.exists(name):
                return HttpResponseNotFound()
            answer = FileResponse(storage.open(name), as_attachment=True, filename=posixpath.basename(name))
        except (SuspiciousOperation, IsADirectoryError):
            return HttpResponseNotFound()
        answer["Cache-Control"] = "private, no-store"
        return answer

    @staticmethod
    def allowed(user, folder):
        """The first folder of a report's path is the SHA-1 of the course's name."""
        if not (user and user.is_authenticated and user.is_active):
            return False
        if user.is_staff or user.is_superuser:
            return True
        from common.djangoapps.student.models import CourseAccessRole
        courses = CourseAccessRole.objects.filter(user=user, role__in=ROLES).values_list("course_id", flat=True)
        return any(hashlib.sha1(str(c).encode()).hexdigest() == folder for c in courses)   # noqa: S324 (a name, not a secret)
