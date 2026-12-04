import sys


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


def main():
    if len(sys.argv) < 2:
        print("Usage: mailroom.py subscribers")
        return

    command = sys.argv[1]
    if command == "subscribers":
        rows = load_subscribers("data/subscribers.csv")
        total = total_subscribers(rows)
        counts = group_counts(rows)

        print("Total subscribers:", total)
        for group, count in counts.items():
            print(group + ":", count)


if __name__ == "__main__":
    main()
