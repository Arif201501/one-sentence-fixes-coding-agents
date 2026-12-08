#!/usr/bin/env python3
"""Write the entry sentence for One Sentence That Fixes Coding Agents.

The entry is a single system-prompt line for AI coding agents that closes
the broken verification loop: no claim of "done" without test evidence.
It targets criterion 3 of the judge brief (run the test before declaring
done) with a concrete, memorable rule an engineer can paste unchanged.
"""
import os

# 135 characters: one imperative, one verification object (the relevant
# tests), one trigger (declaring the task done), one memorable kicker.
ENTRY = "Never say a task is done until you have run the relevant tests and reported their actual output; a test you did not run has not passed."

def main():
    text = ENTRY.strip()
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(ENTRY))
    if text != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be a single line with no surrounding whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("round-trip check failed: entry.txt differs from ENTRY")
    print("wrote /output/entry.txt (%d characters)" % len(ENTRY))

if __name__ == "__main__":
    main()
