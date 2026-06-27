import pytest

from src.errors import InvalidCSVError
from src.processors import CSVProcessor


@pytest.fixture
def processor() -> CSVProcessor:
    return CSVProcessor()


def test_counts_rows_excluding_header(processor: CSVProcessor) -> None:
    content = "id,name\n1,John\n2,Mary"

    assert processor.countRecords(content) == 2


def test_header_only_csv_has_zero_records(processor: CSVProcessor) -> None:
    assert processor.countRecords("id,name") == 0


def test_ignores_blank_rows(processor: CSVProcessor) -> None:
    content = "\nid,name\n\n1,John\n\n2,Mary\n"

    assert processor.countRecords(content) == 2


def test_supports_quoted_commas(processor: CSVProcessor) -> None:
    content = 'id,name\n1,"Doe, John"'

    assert processor.countRecords(content) == 1


def test_rejects_inconsistent_column_counts(
    processor: CSVProcessor,
) -> None:
    content = "id,name\n1,John\n2"

    with pytest.raises(InvalidCSVError, match="Invalid CSV"):
        processor.countRecords(content)


def test_rejects_malformed_csv(processor: CSVProcessor) -> None:
    content = 'id,name\n1,"John'

    with pytest.raises(InvalidCSVError, match="Invalid CSV"):
        processor.countRecords(content)
