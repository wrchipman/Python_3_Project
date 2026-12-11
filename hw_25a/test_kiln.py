from typer.testing import CliRunner

from kiln import app

runner = CliRunner()


def test_unknown_glaze() -> None:
    result = runner.invoke(app, ["fire", "raku"])
    assert result.exit_code == 1
    assert isinstance(result.exception, SystemExit)


def test_fire() -> None:
    result = runner.invoke(app, ["fire", "celadon", "--cone", "5"])
    assert result.exit_code == 0
    assert "firing celadon to 1240 C at cone 5" in result.output


def test_list() -> None:
    result = runner.invoke(app, ["list"])
    assert result.exit_code == 0
    assert "celadon" in result.output and "tenmoku" in result.output
