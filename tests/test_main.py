import pytest

from src.errors import (
    EmptyContentError,
    InvalidContentTypeError,
    InvalidJSONError,
    InvalidXMLError,
    UnsupportedFileTypeError,
)
from src.main import process_file


@pytest.mark.parametrize(
    ("file_type", "content", "expected_count"),
    [
        ("csv", "id,name\n1,John\n2,Mary", 2),
        ("json", '[{"id": 1}, {"id": 2}]', 2),
        (
            "xml",
            "<records><record id='1'/><record id='2'/></records>",
            2,
        ),
    ],
)
def test_processes_supported_file_types(
    file_type: str,
    content: str,
    expected_count: int,
) -> None:
    assert process_file(file_type, content) == {
        "record_count": expected_count
    }


def test_normalizes_file_type() -> None:
    result = process_file(" JSON ", '[{"id": 1}]')

    assert result == {"record_count": 1}


@pytest.mark.parametrize("content", ["", " ", "\n\t"])
def test_rejects_empty_content(content: str) -> None:
    with pytest.raises(
        EmptyContentError,
        match="File content cannot be empty",
    ):
        process_file("csv", content)


def test_rejects_non_string_content() -> None:
    with pytest.raises(
        InvalidContentTypeError,
        match="File content must be a string",
    ):
        process_file("json", None)  # type: ignore[arg-type]


def test_rejects_unsupported_file_type() -> None:
    with pytest.raises(
        UnsupportedFileTypeError,
        match="Unsupported file type: yaml",
    ):
        process_file("yaml", "key: value")


def test_propagates_invalid_json_error() -> None:
    with pytest.raises(InvalidJSONError, match="Invalid JSON"):
        process_file("json", '[{"id": 1},]')


def test_propagates_invalid_xml_error() -> None:
    with pytest.raises(InvalidXMLError, match="Invalid XML"):
        process_file("xml", "<records>")
