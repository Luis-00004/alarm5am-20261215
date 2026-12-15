import os

ENTRY = "Final notice: per our 5:00 A.M. agreement, your consciousness is past due. Please remit immediately to avoid escalation to your mother."


def main() -> None:
    output = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
