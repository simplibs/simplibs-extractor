# ⚠️ `extractor/exceptions` — The Mark of the Library

The library has one exception class of its own, and it is only a **mark**. Every error card and every refused
parameter of simplibs-extractor carries it, next to its usual classes.

## 📚 Table of Contents

* [`SimplibsExtractorError`](#simplibsextractorerror)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#️-exceptions)

---

### `SimplibsExtractorError`

**Catches the errors of this library alone.**

**Parameters:**

It is never constructed on its own; the cards of the library inherit from it.

**Raises:**

* Nothing: it is a class to catch.

**Example usage:**

```python
from simplibs.extractor import SimplibsExtractorError, extract

try:
    extract(source="no_such_folder")
except SimplibsExtractorError as error:
    error.error_name                                # -> 'EXTRACTOR_SOURCE_NOT_FOUND_ERROR'
```

A missing or extra argument stays a plain `TypeError`, and what a step or a renderer of your own raises stays
what it is. `SimpleError` from `simplibs.exception` catches the cards of all simplibs libraries.

<details>
<summary>🔍 Under the hood</summary>

```python
class SimplibsExtractorError(Exception):
```

The class has no body besides its docstring: it holds nothing.

</details>

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

This package raises nothing itself. Which cards carry the mark is listed with the package that raises them.

---

[⬅️ Back to main README](../README.md#️-exceptions)
