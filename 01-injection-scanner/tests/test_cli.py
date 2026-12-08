import pytest

from injection_scanner import __version__
from injection_scanner.cli import main


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_no_targets_returns_usage_error() -> None:
    assert main([]) == 2
