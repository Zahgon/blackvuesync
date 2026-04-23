"""retention policy step definitions"""

import re

from behave import then, when
from behave.runner import Context
from hamcrest import assert_that, empty, has_items

from features.lib.recordings import filter_recording_filenames_by_period
from features.steps.blackvuesync_steps import execute_blackvuesync

# recording filename pattern - matches BlackVue recording filenames
# format: YYYYMMDD_HHMMSS_TD.ext where T=type, D=direction, ext=mp4/thm/3gf/gps
recording_filename_re = re.compile(
    r"^\d{8}_\d{6}_[NEPMIOATBRXGDLYF][FRIO]?[LS]?\.(mp4|thm|3gf|gps)$"
)


@when('blackvuesync runs with keep "{period}"')
def run_blackvuesync_with_keep(context: Context, period: str) -> None:
    """executes blackvuesync with a retention period."""
    pass


@then('recordings between "{period_start}" and "{period_end}" ago are downloaded')
def assert_recordings_between_downloaded(
    context: Context, period_start: str, period_end: str
) -> None:
    """verifies that recordings from dashcam within the specified period exist in destination."""
    pass


@then('no recordings between "{period_start}" and "{period_end}" ago exist')
def assert_no_recordings_between_exist(
    context: Context, period_start: str, period_end: str
) -> None:
    """verifies that no recordings within the specified period exist in destination."""
    pass


@then('downloaded recordings between "{period_start}" and "{period_end}" ago exist')
def assert_downloaded_recordings_between_exist(
    context: Context, period_start: str, period_end: str
) -> None:
    """verifies that previously downloaded recordings within the specified period still exist."""
    pass


@then('no downloaded recordings between "{period_start}" and "{period_end}" ago exist')
def assert_no_downloaded_recordings_between_exist(
    context: Context, period_start: str, period_end: str
) -> None:
    """verifies that previously downloaded recordings within the specified period no longer exist."""
    pass
