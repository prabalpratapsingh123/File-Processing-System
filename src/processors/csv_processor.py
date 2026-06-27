"""CSV file-processing strategy."""

import csv
from io import StringIO

from src.errors import InvalidCSVError
from src.processors.base import FileProcessor


class CSVProcessor(FileProcessor):
    """Validate CSV content and count data rows after its header."""

    def countRecords(self, file_content: str) -> int:
        try:
            reader = csv.reader(StringIO(file_content), strict=True)
            rows = [row for row in reader if self.has_content(row)]
        except (csv.Error, TypeError) as exc:
            raise InvalidCSVError("Invalid CSV") from exc

        if not rows:
            raise InvalidCSVError("Invalid CSV")

        header = rows[0]
        if not header or any(not column.strip() for column in header):
            raise InvalidCSVError("Invalid CSV")

        expected_column_count = len(header)
        if any(len(row) != expected_column_count for row in rows[1:]):
            raise InvalidCSVError("Invalid CSV")

        return len(rows) - 1

    @staticmethod
    def has_content(row: list[str]) -> bool:
        """Ignore physically blank rows without dropping empty data fields."""
        return any(value.strip() for value in row)
