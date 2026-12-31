import pytest
from simplibs.exception import ParamError, SimpleError
from simplibs.exception.testing import assert_exception_function
from simplibs.extractor.cli._helpers import system_options
from simplibs.extractor.cli._validations import raise_list_unknown_system_error
from simplibs.extractor import SimplibsExtractorError


@pytest.mark.parametrize("system", ["nope", "PYTHON", ""], ids=["unknown", "wrong-case", "empty"])
def test_raise_list_unknown_system_error_contract(subtests, system) -> None:
    listed = ", ".join(system_options()) or "(none)"

    exc = assert_exception_function(
        subtests,
        raise_list_unknown_system_error,
        invalid_params=(system,),
        exception_type=ParamError,
        error_name="EXTRACTOR_CONFIG_INVALID_ERROR",
        label="option '--list-profiles'",
        value=system,
        problem=f"No profile is registered for the system {system!r}.",
        expected=f"One of the registered systems: {listed}.",
        how_to_fix="Run --list-systems to see what is installed.",
        exception=(SimplibsExtractorError, ValueError),
        verbose=False,
    )

    # Catchable as the wrapped standard type and as "any error of this library"
    assert isinstance(exc, ValueError)
    assert isinstance(exc, SimpleError)
