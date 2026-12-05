"""The rice cooker's verdict on the household, from its guest book.

Years on the counter earn the cooker opinions about people. Drafts are
ranked by how specific the noticed detail is and whether the turn is
saved for the last few words.
"""

from pathlib import Path

GUEST_BOOK = [
    "Bring her home again; she is the only guest who ever rinsed my "
    "pot before leaving.",
    "You are a wonderful cook and I am proud of every meal we make together.",
    "Please clean me more often, because I work hard and deserve respect.",
]

SPECIFIC = ("rinsed", "pot", "guest", "leaving", "again")
GENERIC = ("wonderful", "proud", "respect", "deserve")


def rank(line):
    score = sum(word in line.lower() for word in SPECIFIC)
    score -= 2 * sum(word in line.lower() for word in GENERIC)
    # A late turn: the telling detail should land near the end.
    tail = " ".join(line.split()[-4:]).lower()
    score += 2 if any(word in tail for word in SPECIFIC) else 0
    # The cooker speaks about its person, never pleads for itself.
    score -= 3 if line.lower().startswith("please") else 0
    return score


def verdict():
    return max(GUEST_BOOK, key=lambda line: (rank(line), -len(line)))


def main():
    line = verdict()
    assert 1 <= len(line) <= 140 and "\n" not in line
    folder = Path("/output") if Path("/output").is_dir() else Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
