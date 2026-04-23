"""include/exclude filter step definitions"""

from __future__ import annotations

import os
import re

from behave import then, when
from behave.runner import Context

from blackvuesync import RECORDING_DIRECTIONS, RECORDING_TYPES
from features.steps.blackvuesync_steps import execute_blackvuesync

_recording_filename_re = re.compile(
    rf"^\d{{8}}_\d{{6}}_([{RECORDING_TYPES}])([{RECORDING_DIRECTIONS}])[LS]?\.(mp4|thm|3gf|gps)$"
)


@when('blackvuesync runs with include "{include}" exclude "{exclude}"')
def run_blackvuesync_with_include_exclude(
    context: Context, include: str, exclude: str
) -> None:
    """executes blackvuesync with --include and --exclude options."""
    pass


@when('blackvuesync runs with include "{include}"')
def run_blackvuesync_with_include(context: Context, include: str) -> None:
    """executes blackvuesync with --include option."""
    pass


@when('blackvuesync runs with exclude "{exclude}"')
def run_blackvuesync_with_exclude(context: Context, exclude: str) -> None:
    """executes blackvuesync with --exclude option."""
    pass


@then('the destination contains "{code}" recordings')
def assert_destination_contains_recordings(context: Context, code: str) -> None:
    """verifies that the destination contains recordings matching the code."""
    pass


@then('the destination does not contain "{code}" recordings')
def assert_destination_does_not_contain_recordings(context: Context, code: str) -> None:
    """verifies that the destination does not contain recordings matching the code."""
    pass


def _find_recordings_matching(dest_dir: str, code: str) -> list[str]:
    """finds recording files in dest_dir matching a filter code."""
    pass
