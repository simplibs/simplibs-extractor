import pytest
from simplibs.extractor.logic.read import is_secret_file


@pytest.mark.parametrize("name", [".env", ".env.local", ".ENV.Production", "server.pem", "api.key", "id_rsa", ".netrc"])
def test_secret_names(name) -> None:
    assert is_secret_file(name) is True


@pytest.mark.parametrize("name", [".env.example", ".env.template", "id_rsa.pub", "environment.py", "keys.md", "a.py"])
def test_ordinary_names(name) -> None:
    assert is_secret_file(name) is False
