from .load_plugins_or_warn import load_plugins_or_warn


_DESIGN_NOTES = """
# scripts/_helpers — Private Helpers of the Scripts

Plain imports only.

## Internal Components Registry

| Component      | Type     | Description                                          |
| :------------- | :------- | :--------------------------------------------------- |
| `load_plugins_or_warn` | Function | Loads the add-ons and warns about failed ones. |
"""
