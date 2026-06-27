from pathlib import Path

import pytest

from src.cli import main


@pytest.mark.parametrize(
    "sample_path",
    [
        Path("examples/sample.csv"),
        Path("examples/sample.json"),
        Path("examples/sample.xml"),
    ],
)
def test_cli_processes_sample_files(capsys, sample_path: Path) -> None:

    exit_code = main([str(sample_path)])

    assert exit_code == 0
    assert capsys.readouterr().out.strip() == '{"record_count": 3}'


def test_cli_reports_missing_file(capsys) -> None:
    exit_code = main(["examples/missing.csv"])

    assert exit_code == 1
    assert capsys.readouterr().out.startswith("Error:")
