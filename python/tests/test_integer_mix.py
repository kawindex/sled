from pathlib import Path
from typing import Dict, List

import pytest

import parsled


class TestIntegerMix:
    @pytest.fixture(scope="class")
    def arbitrary_key(self) -> str:
        return "data"

    @pytest.fixture(scope="class")
    def sled_path(self, core_test_data_dir: Path) -> Path:
        return core_test_data_dir.joinpath("integer-mix.sd")

    @pytest.fixture(scope="class")
    def sled_text(self, sled_path: Path) -> str:
        return sled_path.read_text()

    @pytest.fixture(scope="class")
    def expected_dict(self, arbitrary_key: str) -> Dict[str, List[int]]:
        expected_list = [
            123,
            -456,
            789,
            987,
            -987,
            456,
            62_831_853,
            10_033_000,
            -5089,
            0,
            0,
            0,
        ]
        return {arbitrary_key: expected_list}

    def test_parser(
        self,
        sled_text: str,
        expected_dict: Dict[str, List[int]],
        arbitrary_key: str,
    ) -> None:
        actual_dict = parsled.from_sled(sled_text)
        assert expected_dict == actual_dict
        actual_list = actual_dict[arbitrary_key]
        for actual in actual_list:
            assert isinstance(actual, int)

    def test_round_trip(
        self, expected_dict: Dict[str, List[int]], arbitrary_key: str
    ) -> None:
        sled_text = parsled.to_sled(expected_dict)
        round_trip_dict = parsled.from_sled(sled_text)

        assert expected_dict == round_trip_dict
        round_trip_list = round_trip_dict[arbitrary_key]
        for actual in round_trip_list:
            assert isinstance(actual, int)

    def test_round_trip_mini(
        self, expected_dict: Dict[str, List[int]], arbitrary_key: str
    ) -> None:
        sled_text = parsled.to_sled_mini(expected_dict)
        round_trip_dict = parsled.from_sled(sled_text)

        assert expected_dict == round_trip_dict
        round_trip_list = round_trip_dict[arbitrary_key]
        for actual in round_trip_list:
            assert isinstance(actual, int)

    def test_round_trip_serializer(
        self,
        each_sled_serializer,
        expected_dict: Dict[str, List[int]],
        arbitrary_key: str,
    ) -> None:
        sled_text = each_sled_serializer.to_sled(expected_dict)
        round_trip_dict = parsled.from_sled(sled_text)

        assert expected_dict == round_trip_dict
        round_trip_list = round_trip_dict[arbitrary_key]
        for actual in round_trip_list:
            assert isinstance(actual, int)
