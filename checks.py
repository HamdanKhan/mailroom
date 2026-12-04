from mailroom import load_subscribers, total_subscribers, group_counts

rows = load_subscribers("data/subscribers.csv")

assert total_subscribers(rows) == 24

counts = group_counts(rows)
assert counts["tea-curious"] == 8
assert counts["gift-buyers"] == 8
assert counts["daily-drinkers"] == 8

print("All checks passed.")
