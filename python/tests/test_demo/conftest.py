from pathlib import Path

import pytest


@pytest.fixture(scope="package")
def demo_data_dir(sled_test_data_dir: Path) -> Path:
    return sled_test_data_dir.joinpath("demo")
