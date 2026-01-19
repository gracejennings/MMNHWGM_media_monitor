import logging
import logging.config
from datetime import datetime
from pathlib import Path


def _configure_logging(log_file: Path, level: int) -> None:
    log_file.parent.mkdir(parents=True, exist_ok=True)

    logging_config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "standard": {
                "format": (
                    "%(asctime)s | %(levelname)-8s | "
                    "%(name)s | %(message)s"
                )
            },
            "console": {
                "format": "%(levelname)-8s | %(name)s | %(message)s"
            },
        },
        "handlers": {
            "file": {
                "class": "logging.FileHandler",
                "filename": str(log_file),
                "level": level,
                "formatter": "standard",
                "encoding": "utf-8",
            },
            "console": {
                "class": "logging.StreamHandler",
                "level": level,
                "formatter": "console",
            },
        },
        "root": {
            "level": level,
            "handlers": ["file", "console"],
        },
    }

    logging.config.dictConfig(logging_config)

def setup_daily_logging(
    log_root: str | Path = "data/logs/daily",
    level: int = logging.INFO,
) -> None:
    today = datetime.utcnow().strftime("%Y-%m-%d")
    log_file = Path(log_root) / f"{today}.log"

    _configure_logging(log_file, level)


def setup_archive_logging(
    log_root: str | Path = "data/logs/archive",
    level: int = logging.INFO,
) -> None:
    run_id = datetime.utcnow().strftime("%Y-%m-%d_%H-%M-%S")
    log_file = Path(log_root) / f"archive_{run_id}.log"

    _configure_logging(log_file, level)

def setup_test_logging(
    log_root: str | Path = "data/logs/tests",
    level: int = logging.DEBUG,
) -> None:
    log_file = Path(log_root) / "test.log"

    _configure_logging(log_file, level)
