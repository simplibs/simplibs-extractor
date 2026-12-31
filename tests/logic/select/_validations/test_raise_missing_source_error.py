from simplibs.exception import ParamError, SimpleError
from simplibs.exception.testing import assert_exception_function
from simplibs.extractor.logic.select._validations import raise_missing_source_error
from simplibs.extractor import SimplibsExtractorError


def test_raise_missing_source_error_contract(subtests) -> None:
    exc = assert_exception_function(
        subtests,
        raise_missing_source_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="EXTRACTOR_CONFIG_INVALID_ERROR",
        label="parameter 'source'",
        value=None,
        problem="No config and no 'source' were given.",
        expected="An ExtractionConfig, or at least source='path/to/folder'.",
        how_to_fix="Pass a config, or pass source=... as a keyword.",
        exception=(SimplibsExtractorError, ValueError),
        verbose=False,
    )

    # Catchable as the wrapped standard type and as "any error of this library"
    assert isinstance(exc, ValueError)
    assert isinstance(exc, SimpleError)
