from pathlib import Path

import yaml

SOURCES_PATH = Path(__file__).with_name("sources.yaml")


def load_sources(path: Path = SOURCES_PATH, enabled_only: bool = True) -> dict:
    data = yaml.safe_load(path.read_text())

    sources = data.get("sources", {})
    if enabled_only:
        sources = {k: v for k, v in sources.items() if v.get("enabled", False)}

    return sources


def get_source(name: str, **kwargs) -> dict:
    try:
        return load_sources(**kwargs)[name]
    except KeyError:
        raise KeyError(f"Can't find source: {name}")
