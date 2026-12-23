# QA Test Report

## Scenario B - special rule

The total must be at least 100 SAR for an order to be ready. I checked the boundary cases by tracing `order_status()` in `rules.py`. The boundary bug was reproduced in commit `cc2b6a6` on PR #7, not on the original main branch.

| Test input | Expected | Before fix | After fix | Result |
| --- | --- | --- | --- | --- |
| 99 SAR | `on_hold` | `on_hold` | `on_hold` | Pass |
| 100 SAR | `ready` | `on_hold` | `ready` | Pass |
| 101 SAR | `ready` | `ready` | `ready` | Pass |

**Wrong line:** `rules.py`, line 18: `if total_sar <= 100:`. The condition incorrectly includes 100. The fix changes it to `if total_sar < 100:`.

The developer fixed only that line in commit `39d3d0f`. I documented the failing case on issue #5 and approved PR #7 after checking the corrected logic.

## Additional invalid-input test

On the original main branch (file commit `ab315b0`), the normal 99 and 100 SAR cases passed. `order_status(float("nan"))` returns `ready`, but it should return `on_hold` because NaN is not a valid total. The comparison on line 18 is false for NaN. This is a separate extra case, reported in issue #4, and remains open.


## Manual limit checks (issue #8)

I traced `can_create(people, total_sar)` in `rules.py` at commit `69236f3` to follow up on my review suggestion in PR #1.

| People | Total (SAR) | Expected | Actual (manual trace) | Result |
| --- | --- | --- | --- | --- |
| 1 | 100 | False | False | Pass |
| 2 | 100 | True | True | Pass |
| 6 | 100 | True | True | Pass |
| 7 | 100 | False | False | Pass |
| 2 | 99 | False | False | Pass |

The checks pass because `can_create` rejects groups below 2 or above 6 and requires a total of at least 100 SAR. These are manual checks, not automated test results. The extra invalid-total issue #4 is still open.
