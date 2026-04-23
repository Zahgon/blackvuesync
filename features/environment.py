import logging
import shutil
import tempfile
import uuid
from pathlib import Path

from behave.model import Scenario, Step
from behave.runner import Context
from testcontainers.core.container import DockerContainer
from testcontainers.core.image import DockerImage
from testcontainers.core.network import Network

from features.lib.docker import get_docker_image
from features.mock_dashcam import MockDashcam

# logger for environment hooks
logger = logging.getLogger("features.steps")


def _setup_direct_mode(context: Context) -> None:
    """sets up mock dashcam in direct (threaded) mode"""
    pass


def _setup_docker_mode(context: Context) -> None:
    """sets up docker mode with containerized mock dashcam"""
    pass


def before_all(context: Context) -> None:
    """before all"""
    pass


def after_all(context: Context) -> None:
    """after all"""
    pass


def _combine_coverage(test_run_dir: Path) -> None:
    """copies all coverage files from scenario directories to project root."""
    pass


def before_scenario(context: Context, scenario: Scenario) -> None:
    """before scenario"""
    pass


def after_scenario(context: Context, scenario: Scenario) -> None:
    """after scenario"""
    pass


def before_step(context: Context, step: Step) -> None:
    """before each step"""
    pass


def after_step(context: Context, step: Step) -> None:
    """after each step"""
    pass
