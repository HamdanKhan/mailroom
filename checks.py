from datetime import date

from mailroom import (
    load_subscribers,
    total_subscribers,
    group_counts,
    count_recent_subscribers,
    next_send_date,
)

rows = load_subscribers("data/subscribers.csv")

assert total_subscribers(rows) == 24

counts = group_counts(rows)
assert counts["tea-curious"] == 8
assert counts["gift-buyers"] == 8
assert counts["daily-drinkers"] == 8

assert count_recent_subscribers(rows, date(2026, 11, 20), 30) == 7

assert next_send_date(date(2026, 11, 20)) == date(2026, 12, 7)
assert next_send_date(date(2026, 12, 7)) == date(2027, 1, 4)

print("All checks passed.")
