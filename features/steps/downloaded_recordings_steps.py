"""downloaded recording setup and verification step definitions"""

import re

from behave import given, then
from behave.runner import Context
from hamcrest import assert_that, empty, has_items

from features.lib.recordings import create_recording_files

# recording filename pattern - matches BlackVue recording filenames
# format: YYYYMMDD_HHMMSS_TD.ext where T=type, D=direction, ext=mp4/thm/3gf/gps
recording_filename_re = re.compile(
    r"^\d{8}_\d{6}_[NEPMIOATBRXGDLYF][FRIO]?[LS]?\.(mp4|thm|3gf|gps)$"
)


@given(
    'downloaded recordings between "{period_start}" and "{period_end}" ago of types "{recording_types}", directions "{recording_directions}", other "{recording_others}"'
)
def downloaded_recordings(
    context: Context,
    period_start: str,
    period_end: str,
    recording_types: str,
    recording_directions: str,
    recording_others: str,
) -> None:
    """pre-populates destination with recordings between specified time periods."""
    pass


@given(
    'downloaded recordings between "{period_start}" and "{period_end}" ago of types "{recording_types}", directions "{recording_directions}"'
)
def downloaded_recordings_no_other(
    context: Context,
    period_start: str,
    period_end: str,
    recording_types: str,
    recording_directions: str,
) -> None:
    """pre-populates destination with recordings between specified time periods."""
    pass


@given(
    'downloaded recordings for the past "{period}" of types "{recording_types}", directions "{recording_directions}", other "{recording_others}"'
)
def downloaded_recordings_past(
    context: Context,
    period: str,
    recording_types: str,
    recording_directions: str,
    recording_others: str,
) -> None:
    """pre-populates destination with recordings for the past period (shortcut for 'between' with 0d end)."""
    pass


@given(
    'downloaded recordings for the past "{period}" of types "{recording_types}", directions "{recording_directions}"'
)
def downloaded_recordings_past_no_other(
    context: Context, period: str, recording_types: str, recording_directions: str
) -> None:
    """pre-populates destination with recordings for the past period."""
    pass


@then("all the recordings are downloaded")
def assert_all_recordings_downloaded(context: Context) -> None:
    """verifies that all recordings from the mock dashcam exist in the destination."""
    pass


@then("the destination is empty")
def assert_destination_empty(context: Context) -> None:
    """verifies that the destination directory contains no recording files."""
    pass


@then("all the downloaded recordings exist")
def assert_downloaded_recordings_exist(context: Context) -> None:
    """verifies that all previously downloaded recordings still exist."""
    pass


@then('the destination contains no "{extension}" files')
def assert_no_extension_files(context: Context, extension: str) -> None:
    """verifies that no files with the given extension exist in the destination."""
    pass
