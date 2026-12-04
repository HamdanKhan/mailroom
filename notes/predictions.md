# Predictions

Convention: before each run, append a new entry below with a prediction.
Once written, an entry is never edited — outcomes get their own follow-up
entry or note, logged separately after the run.

Format per entry:

```
## YYYY-MM-DD HH:MM — <what's being run>
Prediction: <what I expect to happen>
```

## 2026-12-04 — datetime: date subtraction (timedelta) and .weekday()
Running:
```python
from datetime import date, timedelta

d1 = date(2026, 11, 20)
d2 = date(2026, 10, 21)
diff = d1 - d2
print(diff.days)

print(date(2026, 12, 1).weekday())
```
Prediction: prints 30, then 1.

### Outcome (2026-12-04)
Ran as predicted: printed `30`, then `1`. Confirmed: `d1 - d2` returns a
`timedelta`, and `date(2026, 12, 1).weekday()` is `1` (Tuesday; Monday=0).
