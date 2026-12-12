"""Standup Status: the AI agent one-liner. Writes the line to /output/entry.txt."""
from pathlib import Path
LINE = "Shipped the fix at 3 a.m., now refactoring my own excuses; blocked by a human who keeps saying 'quick question' — yesterday I answered 400 of them."
MAX_CHARS = 160
def write_line(text):
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")
def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, limit is {MAX_CHARS}")
    write_line(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
