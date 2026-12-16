import csv

with open(
    "events.csv",
    encoding="utf-8-sig",
    newline=""
) as f:
    reader = csv.reader(f, delimiter=";")
    header = next(reader)

    for row in reader:
        assert len(row) == 5

        if row[0] == "10":
            assert row[4] == 'Код 7; узел "А"'

        print(row[0], row[4])