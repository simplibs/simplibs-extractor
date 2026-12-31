from .clean_name import clean_name


_DESIGN_NOTES = """
# logic/_commons — Helpers Shared by Several Phases

Plain imports only. The phases of `logic/` do not import each other; what
two of them need lives here.

## Internal Components Registry

| Component          | Type     | Description                                      |
| :----------------- | :------- | :----------------------------------------------- |
| `clean_name`       | Function | A file name that is safe to show on one line.    |
"""
