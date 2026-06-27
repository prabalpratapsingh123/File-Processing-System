# File Processing Platform

A small, extensible Python platform that validates CSV, JSON, and XML
content and returns the number of records found.

## Requirements

- Python 3.10 or newer
- `pip`

The application uses only the Python standard library. `pytest` is the
only development dependency.

## Setup

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\activate
```

## Usage

Process the included sample file from the project root:

```bash
python -m src.cli examples/sample.csv
python -m src.cli examples/sample.json
python -m src.cli examples/sample.xml
```

Each command produces:

```json
{"record_count": 3}
```

The command infers the file type from its extension. It can also be
provided explicitly:

```bash
python -m src.cli path/to/input.txt --type csv
```

The application can also be called directly from Python by importing
`process_file(file_type, file_content)`:

```python
from src.main import process_file

csv_content = """id,name
1,John
2,Mary
"""

result = process_file("csv", csv_content)
print(result)
```

Output:

```python
{"record_count": 2}
```

The supported file types are `csv`, `json`, and `xml`. File-type matching
is case-insensitive and ignores surrounding whitespace.

## Running the tests

Run the complete test suite from the project root:

```bash
python -m pytest
```

For compact output:

```bash
python -m pytest -q
```

## Processing rules

### CSV

- The first non-blank row is the header.
- Each subsequent non-blank row is one record.
- All data rows must contain the same number of columns as the header.
- Quoted fields are supported.
- A header with no data rows returns a count of zero.

### JSON

- The top-level JSON value must be an array.
- Every element in the array is one record.
- An empty array returns a count of zero.

### XML

- Every direct child of the root element is one record.
- Nested elements are treated as fields and are not counted separately.
- A root element with no children returns a count of zero.

## Error handling

The application raises focused exceptions with stable, meaningful
messages:

| Scenario | Message |
| --- | --- |
| Empty or whitespace-only content | `File content cannot be empty` |
| Non-text content | `File content must be a string` |
| Unsupported type | `Unsupported file type: <type>` |
| Invalid CSV | `Invalid CSV` |
| Invalid JSON | `Invalid JSON` |
| Invalid XML | `Invalid XML` |

All application exceptions inherit from `FileProcessingError`, allowing a
caller to catch either a specific error or the complete application error
family.

## Application flow

```mermaid
flowchart TD
    A["process_file(file_type, file_content)"] --> B{"Content is valid text?"}
    B -- No --> C["Raise content error"]
    B -- Yes --> D["Normalize file type"]
    D --> E{"Processor registered?"}
    E -- No --> F["Raise unsupported-type error"]
    E -- Yes --> G["Factory creates processor"]
    G --> H["Processor validates and parses content"]
    H --> I{"Content valid for format?"}
    I -- No --> J["Raise format-specific error"]
    I -- Yes --> K["Count records"]
    K --> L["Return record_count"]
```

## Design patterns

### Strategy

`FileProcessor` defines the common `count_records()` contract. The
`CSVProcessor`, `JSONProcessor`, and `XMLProcessor` classes provide
independent parsing strategies behind that contract.

This keeps format-specific validation and parsing isolated. Changing the
CSV implementation, for example, does not affect JSON, XML, or the public
entry point.

### Factory

`ProcessorFactory` selects and creates the strategy registered for the
requested file type. `process_file()` depends on the shared processor
contract instead of concrete processor classes.

The factory uses a registry rather than a conditional chain, keeping the
selection logic small as formats are added.

### Separation of responsibilities

- `main.py` validates shared input and formats the response.
- `factory/` registers and selects processors.
- `processors/` contains format-specific validation and counting.
- `errors.py` defines the public application error hierarchy.
- `tests/` verifies each unit and the integrated workflow.

## Adding another file type

To add YAML support:

1. Create `YAMLProcessor` implementing `FileProcessor`.
2. Register it in `build_default_factory()`:

   ```python
   factory.register("yaml", YAMLProcessor)
   ```

3. Add focused processor and integration tests.

No changes are required in `process_file()` or any existing processor.

## Project structure

```text
file-processing-platform/
├── src/
│   ├── factory/
│   │   ├── default_factory.py
│   │   └── processor_factory.py
│   ├── processors/
│   │   ├── base.py
│   │   ├── csv_processor.py
│   │   ├── json_processor.py
│   │   └── xml_processor.py
│   ├── errors.py
│   ├── cli.py
│   └── main.py
├── examples/
│   ├── sample.csv
│   ├── sample.json
│   └── sample.xml
├── tests/
│   ├── test_cli.py
│   ├── test_csv_processor.py
│   ├── test_json_processor.py
│   ├── test_main.py
│   ├── test_processor_factory.py
│   └── test_xml_processor.py
├── README.md
└── requirements.txt
```
