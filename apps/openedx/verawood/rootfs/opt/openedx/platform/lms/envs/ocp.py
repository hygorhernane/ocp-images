# SPDX-License-Identifier: AGPL-3.0-only
"""LMS settings of this image: Open edX's production settings, fed from environment variables."""
import os as _os

from openedx_ocp import apply as _apply
from openedx_ocp import config as _config

_fd = _config.prepare("lms")
from lms.envs.production import *  # noqa: E402,F403

_os.close(_fd)
_apply.lms(globals())
