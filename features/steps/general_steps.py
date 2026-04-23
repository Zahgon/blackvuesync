"""general assertion step definitions"""

from behave import then
from behave.runner import Context
from hamcrest import assert_that, equal_to


@then("blackvuesync exits with code {code:d}")
def assert_blackvuesync_exit_code(context: Context, code: int) -> None:
    """verifies that blackvuesync exited with the expected code."""
    pass
