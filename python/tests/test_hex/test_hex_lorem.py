from pathlib import Path
from typing import Any, Dict, Mapping

import pytest

import parsled
from parsled._serializer_basic import BinaryPayload


@pytest.fixture(scope="module")
def lorem_ipsum() -> bytes:
    return (
        b'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do '
        b'eiusmod tempor incididunt ut labore et dolore magna aliqua. '
        b'Ut enim ad minim veniam, quis nostrud exercitation ullamco '
        b'laboris nisi ut aliquip ex ea commodo consequat. Duis aute '
        b'irure dolor in reprehenderit in voluptate velit esse cillum '
        b'dolore eu fugiat nulla pariatur. Excepteur sint occaecat '
        b'cupidatat non proident, sunt in culpa qui officia deserunt '
        b'mollit anim id est laborum.'
    )


class TestHexLoremParse:
    @pytest.fixture(scope="class")
    def sled_path(self, core_test_data_dir: Path) -> Path:
        return core_test_data_dir.joinpath("hex-lorem.sd")

    @pytest.fixture(scope="class")
    def sled_text(self, sled_path: Path) -> str:
        return sled_path.read_text()

    @pytest.fixture(scope="class")
    def expected_data(self, lorem_ipsum: bytes) -> Dict[str, parsled.Entity]:
        by_separator = {
            "nothing": lorem_ipsum,
            "underscore": lorem_ipsum,
            "space": lorem_ipsum,
            "tab": lorem_ipsum,
        }
        return {
            "UPPER": by_separator,
            "lower": by_separator,
            "mix": lorem_ipsum,
        }

    def test_parse(
        self, sled_text: str, expected_data: Dict[str, parsled.Entity]
    ) -> None:
        actual_data = parsled.from_sled(sled_text)
        assert expected_data == actual_data


class TestHexLoremRoundTrip:
    @pytest.fixture(scope="class")
    def arbitrary_key(self) -> str:
        return "bin"

    @pytest.fixture(scope="class")
    def expected_data(
        self, lorem_ipsum: bytes, arbitrary_key: str
    ) -> Dict[str, bytes]:
        return {arbitrary_key: lorem_ipsum}

    @pytest.fixture(scope="class", params=(True, False))
    def input_data(
        self,
        request: pytest.FixtureRequest,
        expected_data: Dict[str, bytes],
    ) -> Dict[str, BinaryPayload]:
        if request.param:
            return {k: bytearray(b) for k, b in expected_data.items()}
        else:
            return expected_data

    def test_round_trip(
        self,
        input_data: Dict[str, BinaryPayload],
        expected_data: Dict[str, bytes],
    ) -> None:
        sled_text = parsled.to_sled(input_data)
        round_trip_data = parsled.from_sled(sled_text)
        assert expected_data == round_trip_data

    def test_round_trip_with_hex_kwargs(
        self,
        input_data: Dict[str, BinaryPayload],
        expected_data: Dict[str, bytes],
        sled_serializer_hex_kwargs: Mapping[str, Any],
    ) -> None:
        sled_text = parsled.to_sled(input_data, **sled_serializer_hex_kwargs)
        round_trip_data = parsled.from_sled(sled_text)
        assert expected_data == round_trip_data

    def test_round_trip_mini(
        self,
        input_data: Dict[str, BinaryPayload],
        expected_data: Dict[str, bytes],
    ) -> None:
        sled_text = parsled.to_sled_mini(input_data)
        round_trip_data = parsled.from_sled(sled_text)
        assert expected_data == round_trip_data

    def test_round_trip_mini_with_hex_kwargs(
        self,
        input_data: Dict[str, BinaryPayload],
        expected_data: Dict[str, bytes],
        sled_serializer_mini_hex_kwargs: Mapping[str, Any],
    ) -> None:
        sled_text = parsled.to_sled_mini(
            input_data,
            **sled_serializer_mini_hex_kwargs,
        )
        round_trip_data = parsled.from_sled(sled_text)
        assert expected_data == round_trip_data

    def test_round_trip_serializer(
        self,
        each_sled_serializer, 
        input_data: Dict[str, BinaryPayload],
        expected_data: Dict[str, bytes],
    ) -> None:
        sled_text = each_sled_serializer.to_sled(input_data)
        round_trip_data = parsled.from_sled(sled_text)
        assert expected_data == round_trip_data

    def test_round_trip_serializer_with_hex_kwargs(
        self,
        input_data: Dict[str, BinaryPayload],
        expected_data: Dict[str, bytes],
        sled_serializer_with_hex_kwargs: parsled.SledSerializer,
    ) -> None:
        sled_text = sled_serializer_with_hex_kwargs.to_sled(input_data)
        round_trip_data = parsled.from_sled(sled_text)
        assert expected_data == round_trip_data

    def test_round_trip_serializer_mini_with_hex_kwargs(
        self,
        input_data: Dict[str, BinaryPayload],
        expected_data: Dict[str, bytes],
        sled_serializer_mini_with_hex_kwargs: parsled.SledSerializerMini,
    ) -> None:
        sled_text = sled_serializer_mini_with_hex_kwargs.to_sled(input_data)
        round_trip_data = parsled.from_sled(sled_text)
        assert expected_data == round_trip_data

    def test_round_trip_serializer_basic_with_hex_kwargs(
        self,
        input_data: Dict[str, BinaryPayload],
        expected_data: Dict[str, bytes],
        sled_serializer_basic_with_hex_kwargs: parsled._serializer_basic.SledSerializerBasic,
    ) -> None:
        sled_text = sled_serializer_basic_with_hex_kwargs.to_sled(input_data)
        round_trip_data = parsled.from_sled(sled_text)
        assert expected_data == round_trip_data
