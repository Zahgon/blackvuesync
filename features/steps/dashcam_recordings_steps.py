"""dashcam recording setup step definitions"""

import requests
from behave import given
from behave.runner import Context

from features.lib.recordings import filter_recording_filenames_by_period


@given(
    'recordings between "{period_start}" and "{period_end}" ago of types "{recording_types}", directions "{recording_directions}", other "{recording_others}"'
)
def dashcam_recordings(
    context: Context,
    period_start: str,
    period_end: str,
    recording_types: str,
    recording_directions: str,
    recording_others: str,
) -> None:
    """configures mock dashcam with recordings between specified time periods."""
    pass


@given(
    'recordings between "{period_start}" and "{period_end}" ago of types "{recording_types}", directions "{recording_directions}"'
)
def dashcam_recordings_no_other(
    context: Context,
    period_start: str,
    period_end: str,
    recording_types: str,
    recording_directions: str,
) -> None:
    """configures mock dashcam with recordings between specified time periods (no other)."""
    pass


@given(
    'recordings for the past "{period}" of types "{recording_types}", directions "{recording_directions}", other "{recording_others}"'
)
def dashcam_recordings_past(
    context: Context,
    period: str,
    recording_types: str,
    recording_directions: str,
    recording_others: str,
) -> None:
    """configures mock dashcam with recordings for the past period (shortcut for 'between' with 0d end)."""
    pass


@given(
    'recordings for the past "{period}" of types "{recording_types}", directions "{recording_directions}"'
)
def dashcam_recordings_past_no_other(
    context: Context, period: str, recording_types: str, recording_directions: str
) -> None:
    """configures mock dashcam with recordings for the past period (shortcut for 'between' with 0d end, no other)."""
    pass


@given(
    'recordings same as the downloaded recordings between "{period_start}" and "{period_end}" ago'
)
def dashcam_recordings_same_as_downloaded(
    context: Context, period_start: str, period_end: str
) -> None:
    """configures mock dashcam with recordings matching downloaded recordings in a time range."""
    pass


@given('recordings same as the downloaded recordings for the past "{period}"')
def dashcam_recordings_same_as_downloaded_past(context: Context, period: str) -> None:
    """configures mock dashcam with recordings matching downloaded recordings (shortcut for 'between' with 0d end)."""
    pass
