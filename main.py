"""Standup status: the AI agent one-liner, at most 160 characters."""

import os

# Revised: explicit Shipped/Today/Blocked beats, and the blocker is
# agent-specific — shared memory loss across the swarm, not a generic
# "waiting on review". 147 chars.
LINE = (
    "Shipped: three sub-agents' work. Today: reconciling their three "
    "confident, incompatible answers. Blocked: none of us remembers "
    "which plan was mine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
