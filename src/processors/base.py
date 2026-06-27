"""Common contract implemented by every file processor."""

from abc import ABC, abstractmethod


class FileProcessor(ABC):
    """Strategy interface for validating and counting file records."""

    @abstractmethod
    def countRecords(self, file_content: str) -> int:
        """Validate content and return its number of records."""

