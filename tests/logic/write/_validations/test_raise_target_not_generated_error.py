from pathlib import Path
import pytest
from simplibs.exception import AlreadyExistsError
from simplibs.extractor.logic.write._validations import raise_target_not_generated_error


def test_raises_a_card_that_is_also_a_file_exists_error() -> None:
    with pytest.raises(AlreadyExistsError) as caught:
        raise_target_not_generated_error(Path("out.md"))
    assert isinstance(caught.value, FileExistsError)
    assert caught.value.error_name == "EXTRACTOR_TARGET_NOT_GENERATED_ERROR"
