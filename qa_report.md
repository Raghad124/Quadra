# QA Test Report

Checked `order_status()` in `rules.py` on the main branch (file commit `ab315b0`).

| Test input | Expected | Actual | Result |
| --- | --- | --- | --- |
| 99 SAR | `on_hold` | `on_hold` | Pass |
| 100 SAR | `ready` | `ready` | Pass |
| `float("nan")` | `on_hold` | `ready` | Fail |

## Bug found

The last case is an extra invalid-input test. NaN passes the number type check, but the condition on line 18 (`if total_sar < 100:`) is false. The function returns `ready` even though the order total is invalid.

To reproduce:

```python
from rules import order_status
print(order_status(float("nan")))
```

Reported in issue #4. The developer can fix the condition, and the QA team can retest both the failing case and the 99/100 SAR boundary cases.
