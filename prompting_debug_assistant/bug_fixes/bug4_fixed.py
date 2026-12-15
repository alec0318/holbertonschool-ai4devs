import csv
import io

DATA = """name,score
Ana,88
Luis,92
Marta,79
"""


def average_score(text):
    reader = csv.DictReader(io.StringIO(text))
    total = 0
    count = 0
    for row in reader:
        total += int(row["score"])
        count += 1
    return total / count


print(f"Average score: {average_score(DATA):.2f}")

assert round(average_score(DATA), 2) == 86.33
assert average_score("name,score\nA,10\nB,20\n") == 15
