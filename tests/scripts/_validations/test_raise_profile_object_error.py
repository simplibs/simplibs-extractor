import pytest
from simplibs.exception import ParamError
from simplibs.extractor.scripts._validations import raise_profile_object_error


def test_raises_a_card_that_is_also_a_type_error() -> None:
    with pytest.raises(ParamError) as caught:
        raise_profile_object_error(object())
    assert isinstance(caught.value, TypeError)
    assert caught.value.error_name == "EXTRACTOR_CONFIG_INVALID_ERROR"
