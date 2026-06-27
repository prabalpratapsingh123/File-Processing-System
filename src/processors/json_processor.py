"""JSON file-processing strategy."""

import json

from src.errors import InvalidJSONError
from src.processors.base import FileProcessor


class JSONProcessor(FileProcessor):
    """Validate a top-level JSON array and count its elements."""

    def countRecords(self, file_content: str) -> int:
        try:
            records = json.loads(file_content)
        except (json.JSONDecodeError, TypeError) as exc:
            raise InvalidJSONError("Invalid JSON") from exc

        if not isinstance(records, list):
            raise InvalidJSONError("Invalid JSON")

        return len(records)
