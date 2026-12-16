import pytest

from quanmindtooling import __version__
from quanmindtooling.cli import main


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_no_args_exits_cleanly() -> None:
    assert main([]) == 0
