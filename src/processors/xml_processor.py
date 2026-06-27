"""XML file-processing strategy."""

from xml.etree import ElementTree

from src.errors import InvalidXMLError
from src.processors.base import FileProcessor


class XMLProcessor(FileProcessor):
    """Parse XML and count the root element's direct children."""

    def countRecords(self, file_content: str) -> int:
        try:
            root = ElementTree.fromstring(file_content)
        except (ElementTree.ParseError, TypeError) as exc:
            raise InvalidXMLError("Invalid XML") from exc

        return len(root)
