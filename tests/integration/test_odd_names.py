import pytest
from simplibs.extractor import extract, format_summary


@pytest.mark.parametrize("output_format", ["markdown", "plain"])
@pytest.mark.parametrize("name", ["n.a`b", "a\nb.txt", "n.old copy", "bad\udcff.txt"])
def test_an_odd_file_name_does_not_stop_the_run(tmp_path, output_format, name) -> None:
    source = tmp_path / "src"
    source.mkdir()
    try:
        (source / name).write_text("hello\n", encoding="utf-8")
    except (OSError, UnicodeError):
        pytest.skip("this file system does not allow the name")
    result = extract(source=source, target=tmp_path / "out.md", format=output_format)
    assert result.success
    assert "hello" in (tmp_path / "out.md").read_text(encoding="utf-8")
    format_summary(result).encode("utf-8")
