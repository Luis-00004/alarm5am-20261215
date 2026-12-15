"""5:00 A.M. alarm as a polite debt collector.

The gag is corporate courtesy applied to sleep: the alarm never shouts,
it simply serves a formal past-due notice on your consciousness and
threatens the one escalation nobody can ignore — telling your mother.
"""

import os

ENTRY = "Final notice: per our 5:00 A.M. agreement, your consciousness is past due. Please remit immediately to avoid escalation to your mother."


def main() -> None:
    # Fail hard before writing if the line ever breaks the entry gate.
    assert 1 <= len(ENTRY) <= 140, f"ENTRY length {len(ENTRY)} outside 1..140"
    assert ENTRY.endswith("."), "ENTRY must end with a period"
    output = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
