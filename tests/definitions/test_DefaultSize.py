import dataclasses
import pickle
from simplibs.extractor.definitions import DefaultSize, ExtractionConfig


def test_is_an_int() -> None:
    assert DefaultSize(5) == 5
    assert isinstance(DefaultSize(5), int)


def test_marks_only_the_untouched_default() -> None:
    assert isinstance(ExtractionConfig(source="src").max_file_size, DefaultSize)
    assert not isinstance(ExtractionConfig(source="src", max_file_size=1_000_000).max_file_size, DefaultSize)


def test_survives_a_changed_copy_and_pickle() -> None:
    config = ExtractionConfig(source="src")

    assert isinstance(dataclasses.replace(config, title="x").max_file_size, DefaultSize)
    assert isinstance(pickle.loads(pickle.dumps(config)).max_file_size, DefaultSize)
