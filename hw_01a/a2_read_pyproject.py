"""Print name, version and requires-python from a pyproject.toml."""

import sys
import tomllib
from pathlib import Path


def read_project_info(path: str | Path) -> dict[str, str]:
    # tomllib needs binary mode: TOML is defined as UTF-8, and tomllib does the
    # decoding itself instead of trusting the platform's default encoding.
    with open(path, "rb") as f:
        project = tomllib.load(f)["project"]
    return {
        "name": project["name"],
        "version": project["version"],
        "requires_python": project["requires-python"],
    }


def main() -> None:
    path = sys.argv[1]
    try:
        info = read_project_info(path)
    except tomllib.TOMLDecodeError as exc:
        print(f"cannot parse {path}: {exc}")
        sys.exit(1)
    print(f"name: {info['name']}")
    print(f"version: {info['version']}")
    print(f"requires-python: {info['requires_python']}")


if __name__ == "__main__":
    main()
