"""Default processor registrations supported by the application."""

from src.factory.processor_factory import ProcessorFactory
from src.processors import CSVProcessor, JSONProcessor, XMLProcessor


def build_default_factory() -> ProcessorFactory:
    """Create a factory configured with all currently supported formats."""
    factory = ProcessorFactory()
    factory.register("csv", CSVProcessor)
    factory.register("json", JSONProcessor)
    factory.register("xml", XMLProcessor)
    return factory
