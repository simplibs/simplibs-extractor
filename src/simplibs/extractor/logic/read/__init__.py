from .is_generated_file import is_generated_file
from .is_secret_file import is_secret_file
from .read_source import read_source


_DESIGN_NOTES = """
# logic/read — Phase 2: What Is in the Files

Plain imports, no `__all__`.

## Internal Components Registry

| Component           | Type     | Description                                                    |
| :------------------ | :------- | :------------------------------------------------------------- |
| `is_generated_file` | Function | Checks the head of a file for the library's marker.            |
| `is_secret_file`    | Function | Checks a file name against the secret patterns.                |
| `read_source`       | Function | Reads one file, or returns a report that says why it stays out.|
"""
