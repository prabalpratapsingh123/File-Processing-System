"""Public entry point for the file-processing platform."""

from src.errors import EmptyContentError, InvalidContentTypeError
from src.factory import build_default_factory

_processor_factory = build_default_factory()


def process_file(file_type: str, file_content: str) -> dict[str, int]:
    """Validate and process file content using its registered strategy."""
    if not isinstance(file_content, str):
        raise InvalidContentTypeError("File content must be a string")

    if not file_content.strip():
        raise EmptyContentError("File content cannot be empty")

    processor = _processor_factory.create(file_type)
    record_count = processor.countRecords(file_content)
    return {"record_count": record_count}
