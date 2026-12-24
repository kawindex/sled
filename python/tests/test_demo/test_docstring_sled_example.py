from pathlib import Path
from typing import Dict

import pytest

import parsled


@pytest.fixture(scope="module")
def python_docstring_data_dir(demo_data_dir: Path) -> Path:
    return demo_data_dir.joinpath("python-docstring")


@pytest.fixture(scope="module")
def ground_truth_data() -> Dict[str, parsled.Entity]:
    return {
        "name": "John Doe",
        "age": 50,
        "children": ["Jack", "Jill"],
    }


class TestDocstringExampleSledText:
    @pytest.fixture(
        scope="class",
        params=(
            "parser.sd",
            "serializer.sd",
            "serializer-mini.sd",
        ),
    )
    def sled_path(
        self, request: pytest.FixtureRequest, python_docstring_data_dir: Path
    ) -> Path:
        return python_docstring_data_dir.joinpath(request.param)

    @pytest.fixture(scope="class")
    def sled_text(self, sled_path: Path) -> str:
        return sled_path.read_text(encoding="utf-8")

    def test_parse(
        self, sled_text: str, ground_truth_data: Dict[str, parsled.Entity]
    ) -> None:
        actual_data = parsled.from_sled(sled_text)
        assert ground_truth_data == actual_data

    def test_round_trip(
        self, ground_truth_data: Dict[str, parsled.Entity]
    ) -> None:
        sled_text = parsled.to_sled(ground_truth_data)
        round_trip_data = parsled.from_sled(sled_text)
        assert ground_truth_data == round_trip_data

    def test_round_trip_mini(
        self, ground_truth_data: Dict[str, parsled.Entity]
    ) -> None:
        sled_text = parsled.to_sled_mini(ground_truth_data)
        round_trip_data = parsled.from_sled(sled_text)
        assert ground_truth_data == round_trip_data

    def test_round_trip_serializer(
        self, each_sled_serializer, ground_truth_data: Dict[str, parsled.Entity]
    ) -> None:
        sled_text = each_sled_serializer.to_sled(ground_truth_data)
        round_trip_data = parsled.from_sled(sled_text)
        assert ground_truth_data == round_trip_data


class TestSerializerDocstringExample:
    @pytest.fixture(scope="class")
    def sled_path(self, python_docstring_data_dir: Path) -> Path:
        return python_docstring_data_dir.joinpath("serializer.sd")

    @pytest.fixture(scope="class")
    def expected_sled_text(self, sled_path: Path) -> str:
        return sled_path.read_text(encoding="utf-8")

    def test_serialize(
        self,
        sled_serializer: parsled.SledSerializer,
        ground_truth_data: Dict[str, parsled.Entity],
        expected_sled_text: str,
    ) -> None:
        actual_sled_text = sled_serializer.to_sled(ground_truth_data)
        assert expected_sled_text == actual_sled_text


class TestSerializerMiniDocstringExample:
    @pytest.fixture(scope="class")
    def sled_path(self, python_docstring_data_dir: Path) -> Path:
        return python_docstring_data_dir.joinpath("serializer-mini.sd")

    @pytest.fixture(scope="class")
    def expected_sled_text(self, sled_path: Path) -> str:
        return sled_path.read_text(encoding="utf-8")

    def test_serialize(
        self,
        sled_serializer_mini: parsled.SledSerializerMini,
        ground_truth_data: Dict[str, parsled.Entity],
        expected_sled_text: str,
    ) -> None:
        actual_sled_text = sled_serializer_mini.to_sled(ground_truth_data)
        assert expected_sled_text == actual_sled_text
