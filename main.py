"""Write the meeting excuse to /output/entry.txt."""

from pathlib import Path

# Candidates were compared for a blurt-able excuse with a fresh twist;
# taking the agenda's "deep dive" literally landed cleanest.
ENTRY = (
    "Sorry — the agenda said 'deep dive,' so I went under; "
    "someone please tell me if we found anything down there."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
