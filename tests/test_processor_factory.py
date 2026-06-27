import pytest

from src.errors import UnsupportedFileTypeError
from src.factory import ProcessorFactory
from src.processors import FileProcessor


class StubProcessor(FileProcessor):
    def countRecords(self, file_content: str) -> int:
        return 0


def test_factory_creates_registered_processor() -> None:
    factory = ProcessorFactory()
    factory.register("csv", StubProcessor)

    processor = factory.create("csv")

    assert isinstance(processor, StubProcessor)


def test_factory_normalizes_file_type() -> None:
    factory = ProcessorFactory()
    factory.register("csv", StubProcessor)

    processor = factory.create(" CSV ")

    assert isinstance(processor, StubProcessor)


def test_factory_rejects_unsupported_file_type() -> None:
    factory = ProcessorFactory()

    with pytest.raises(
        UnsupportedFileTypeError,
        match="Unsupported file type: yaml",
    ):
        factory.create("yaml")
