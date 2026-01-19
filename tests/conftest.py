import pytest

from mmnhwgm_media_monitor.utils.logging import setup_test_logging


@pytest.fixture(scope="session", autouse=True)
def configure_test_logging():
    setup_test_logging()
