# SPDX-License-Identifier: AGPL-3.0-only
"""A small course for the demo: one section, one unit with text and a question. Written here, so nothing is downloaded."""
import datetime

from . import config

TEXT = """<h3>Welcome</h3><p>This course came with the demo, so that there is something to click on. Open it in Studio to change it, or make your own.</p>"""
QUESTION = """<problem><multiplechoiceresponse><label>Where are courses written in Open edX?</label><choicegroup type="MultipleChoice">
<choice correct="false">In the learner dashboard</choice><choice correct="true">In Studio</choice><choice correct="false">In the mobile app</choice>
</choicegroup></multiplechoiceresponse></problem>"""


def create(say):
    from cms.djangoapps.contentstore.views.course import create_new_course
    from django.contrib.auth import get_user_model
    from opaque_keys.edx.keys import CourseKey
    from xmodule.modulestore.django import modulestore

    from common.djangoapps.student.models import CourseEnrollment
    key = CourseKey.from_string("course-v1:Demo+OPEN101+2026")
    User = get_user_model()
    author = User.objects.get(username=config.env("OPENEDX_ADMIN_USER"))
    store = modulestore()
    if not store.has_course(key):
        fields = {"display_name": "First steps with Open edX", "start": datetime.datetime(2026, 1, 1, tzinfo=datetime.UTC), "self_paced": True}
        create_new_course(author, key.org, key.course, key.run, fields)
        with store.bulk_operations(key):
            course = store.get_course(key)
            section = store.create_child(author.id, course.location, "chapter", fields={"display_name": "Start here"})
            lesson = store.create_child(author.id, section.location, "sequential", fields={"display_name": "Your first lesson", "graded": True, "format": "Homework"})
            unit = store.create_child(author.id, lesson.location, "vertical", fields={"display_name": "Read and answer"})
            store.create_child(author.id, unit.location, "html", fields={"display_name": "Welcome", "data": TEXT})
            store.create_child(author.id, unit.location, "problem", fields={"display_name": "A question", "data": QUESTION, "max_attempts": 3})
            store.publish(section.location, author.id)
        say("demo course created")
    learner = User.objects.filter(username=config.env("OPENEDX_LEARNER_USER", "-")).first()
    if learner and not CourseEnrollment.is_enrolled(learner, key):
        CourseEnrollment.enroll(learner, key, mode="audit")
