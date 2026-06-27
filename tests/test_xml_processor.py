import pytest

from src.errors import InvalidXMLError
from src.processors import XMLProcessor


@pytest.fixture
def processor() -> XMLProcessor:
    return XMLProcessor()


def test_counts_direct_children_as_records(
    processor: XMLProcessor,
) -> None:
    content = """
        <records>
            <record><id>1</id></record>
            <record><id>2</id></record>
        </records>
    """

    assert processor.countRecords(content) == 2


def test_empty_root_has_zero_records(processor: XMLProcessor) -> None:
    assert processor.countRecords("<records />") == 0


def test_does_not_count_nested_fields(processor: XMLProcessor) -> None:
    content = """
        <records>
            <record>
                <id>1</id>
                <name>John</name>
            </record>
        </records>
    """

    assert processor.countRecords(content) == 1


def test_supports_namespaced_elements(processor: XMLProcessor) -> None:
    content = """
        <records xmlns="https://example.com/records">
            <record><id>1</id></record>
            <record><id>2</id></record>
        </records>
    """

    assert processor.countRecords(content) == 2


@pytest.mark.parametrize(
    "content",
    [
        "<records><record></records>",
        "<records>",
        "not-xml",
    ],
)
def test_rejects_malformed_xml(
    processor: XMLProcessor,
    content: str,
) -> None:
    with pytest.raises(InvalidXMLError, match="Invalid XML"):
        processor.countRecords(content)
