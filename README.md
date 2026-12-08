# One Sentence That Fixes Coding Agents

One-line system prompt for coding agents: never declare a task done until you have run the relevant tests and reported their actual output.

> Never say a task is done until you have run the relevant tests and reported their actual output; a test you did not run has not passed.

Entry for the make.fun bounty [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) — paste the line into `CLAUDE.md` (or any agent system prompt) to close the broken verification loop: a task is only done when its tests ran and their output was reported.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` (135 characters, one line).
