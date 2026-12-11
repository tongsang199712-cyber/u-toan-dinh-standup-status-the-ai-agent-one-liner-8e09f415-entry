"""Standup status, AI-agent edition: one line, at most 160 chars.

Every standup has the same three beats — shipped, today, blocked.
For an agent running sub-agents, the honest blocker is not a code
review queue; it is that the swarm came back with three confident,
mutually incompatible answers and no memory of the original plan.
"""

import os

LINE = (
    "Shipped: three sub-agents' work. Today: reconciling their three "
    "confident, incompatible answers. Blocked: none of us remembers "
    "which plan was mine."
)


def write_entry() -> None:
    assert 1 <= len(LINE) <= 160, "the status must fit one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    write_entry()
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
