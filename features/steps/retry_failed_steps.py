"""retry-failed download step definitions"""

import re
import time

import requests
from behave import given, then, when
from behave.runner import Context
from hamcrest import assert_that, empty, has_items

from features.steps.blackvuesync_steps import execute_blackvuesync

# recording filename pattern
recording_filename_re = re.compile(
    r"^\d{8}_\d{6}_[NEPMIOATBRXGDLYF][FRIO]?[LS]?\.(mp4|thm|3gf|gps)$"
)


@given("the first {count:d} mp4 recordings are configured to fail")
def download_errors(context: Context, count: int) -> None:
    """configures the first N mp4 recordings to return download errors."""
    pass


@when("download errors are cleared")
def clear_download_errors(context: Context) -> None:
    """clears all configured download errors."""
    pass


@when('blackvuesync runs with retry-failed-after "{duration}"')
def run_blackvuesync_with_retry_failed_after(context: Context, duration: str) -> None:
    """executes blackvuesync with a retry-failed-after duration."""
    pass


@when("{seconds:d} seconds elapse")
def wait_seconds(_context: Context, seconds: int) -> None:
    """waits for the specified number of seconds."""
    pass


@then("the successful recordings are downloaded")
def assert_successful_recordings_downloaded(context: Context) -> None:
    """verifies that recordings not configured to fail exist in destination."""
    pass


@then("failure markers exist for the failed recordings")
def assert_failure_markers_exist(context: Context) -> None:
    """verifies that .failed marker files exist for failed recordings."""
    pass


@then("the previously failed recordings are not downloaded")
def assert_failed_recordings_not_downloaded(context: Context) -> None:
    """verifies that previously failed recordings are not in destination."""
    pass


@then("no failure markers exist")
def assert_no_failure_markers_exist(context: Context) -> None:
    """verifies that no .failed marker files exist in destination."""
    pass
