import pytest

from src.errors import InvalidJSONError
from src.processors import JSONProcessor


@pytest.fixture
def processor() -> JSONProcessor:
    return JSONProcessor()


def test_counts_top_level_array_items(processor: JSONProcessor) -> None:
    content = '[{"id": 1}, {"id": 2}]'

    assert processor.countRecords(content) == 2


def test_empty_array_has_zero_records(processor: JSONProcessor) -> None:
    assert processor.countRecords("[]") == 0


def test_counts_all_array_element_types(processor: JSONProcessor) -> None:
    content = '[{"id": 1}, null, "record"]'

    assert processor.countRecords(content) == 3


@pytest.mark.parametrize(
    "content",
    [
        '{"id": 1}',
        '"text"',
        "42",
        "null",
    ],
)
def test_rejects_non_array_json(
    processor: JSONProcessor,
    content: str,
) -> None:
    with pytest.raises(InvalidJSONError, match="Invalid JSON"):
        processor.countRecords(content)


@pytest.mark.parametrize(
    "content",
    [
        '[{"id": 1},]',
        '[{"id": 1}',
        "not-json",
    ],
)
def test_rejects_malformed_json(
    processor: JSONProcessor,
    content: str,
) -> None:
    with pytest.raises(InvalidJSONError, match="Invalid JSON"):
        processor.countRecords(content)
