import sys
from datetime import date, timedelta


def load_subscribers(path):
    with open(path) as f:
        lines = f.read().splitlines()

    rows = []
    for line in lines[1:]:
        values = line.split(",")
        row = {
            "first_name": values[0],
            "last_name": values[1],
            "email": values[2],
            "group": values[3],
            "joined_on": values[4],
            "consent": values[5],
        }
        rows.append(row)
    return rows


def total_subscribers(rows):
    return len(rows)


def group_counts(rows):
    counts = {}
    for row in rows:
        group = row["group"]
        if group in counts:
            counts[group] = counts[group] + 1
        else:
            counts[group] = 1
    return counts


def count_recent_subscribers(rows, run_date, since_days):
    count = 0
    for row in rows:
        joined = date.fromisoformat(row["joined_on"])
        diff = (run_date - joined).days
        if diff >= 0 and diff <= since_days:
            count = count + 1
    return count


def next_send_date(run_date):
    if run_date.month == 12:
        next_year = run_date.year + 1
        next_month = 1
    else:
        next_year = run_date.year
        next_month = run_date.month + 1

    first_of_next_month = date(next_year, next_month, 1)
    offset = (0 - first_of_next_month.weekday()) % 7
    return first_of_next_month + timedelta(days=offset)


def parse_args(argv):
    command = argv[0]
    options = {}
    i = 1
    while i < len(argv):
        if argv[i] == "--since-days":
            options["since_days"] = int(argv[i + 1])
            i = i + 2
        elif argv[i] == "--run-date":
            options["run_date"] = argv[i + 1]
            i = i + 2
        else:
            i = i + 1
    return command, options


def main():
    argv = sys.argv[1:]
    if not argv:
        print("Usage: mailroom.py subscribers [--since-days N] [--run-date YYYY-MM-DD]")
        print("       mailroom.py next-send [--run-date YYYY-MM-DD]")
        return

    command, options = parse_args(argv)

    if "run_date" in options:
        run_date = date.fromisoformat(options["run_date"])
    else:
        run_date = date.today()

    if command == "subscribers":
        rows = load_subscribers("data/subscribers.csv")
        total = total_subscribers(rows)
        counts = group_counts(rows)

        print("Total subscribers:", total)
        for group, count in counts.items():
            print(group + ":", count)

        if "since_days" in options:
            recent = count_recent_subscribers(rows, run_date, options["since_days"])
            print("Joined in last", options["since_days"], "days:", recent)

    elif command == "next-send":
        print("Next send:", next_send_date(run_date).isoformat())


if __name__ == "__main__":
    main()
