"""Application-specific exceptions for file processing."""


class FileProcessingError(ValueError):
    """Base exception for errors that can be shown to the caller."""


class EmptyContentError(FileProcessingError):
    """Raised when no processable file content is provided."""


class InvalidContentTypeError(FileProcessingError):
    """Raised when file content is not provided as text."""


class UnsupportedFileTypeError(FileProcessingError):
    """Raised when no processor is registered for a file type."""


class InvalidCSVError(FileProcessingError):
    """Raised when CSV content cannot be parsed as a consistent table."""


class InvalidJSONError(FileProcessingError):
    """Raised when JSON is malformed or does not contain a record array."""


class InvalidXMLError(FileProcessingError):
    """Raised when XML content cannot be parsed."""
