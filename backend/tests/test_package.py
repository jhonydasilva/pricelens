from importlib.metadata import version

import app


def test_backend_package_is_available() -> None:
    assert app.__name__ == "app"


def test_project_version_is_available() -> None:
    assert version("pricelens")
