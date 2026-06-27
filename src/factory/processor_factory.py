"""Registry-based factory for selecting file-processing strategies."""

from collections.abc import Callable

from src.errors import UnsupportedFileTypeError
from src.processors.base import FileProcessor

ProcessorBuilder = Callable[[], FileProcessor]


class ProcessorFactory:
    """Registers and creates processors without coupling callers to classes."""

    def __init__(self) -> None:
        self._processors: dict[str, ProcessorBuilder] = {}

    def register(
        self,
        file_type: str,
        processor_builder: ProcessorBuilder,
    ) -> None:
        """Associate a normalized file type with a processor constructor."""
        normalized_type = self.normalize_file_type(file_type)
        self._processors[normalized_type] = processor_builder

    def create(self, file_type: str) -> FileProcessor:
        """Create the processor registered for the requested file type."""
        normalized_type = self.normalize_file_type(file_type)

        try:
            processor_builder = self._processors[normalized_type]
        except KeyError as exc:
            raise UnsupportedFileTypeError(
                f"Unsupported file type: {normalized_type}"
            ) from exc

        return processor_builder()

    @staticmethod
    def normalize_file_type(file_type: str) -> str:
        """Make file-type matching case-insensitive and whitespace-tolerant."""
        return str(file_type).strip().lower()

