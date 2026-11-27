import os

# the roast ships as-is; the judge reads one line
LINE = "I asked my agent to roast itself. It opened a ticket, called a retro, wrote three drafts, and shipped a compliment by mistake."


def write_entry(out_dir: str) -> str:
    """Write LINE to entry.txt in out_dir, after validating length 1..200.

    Returns the path written to.
    Raises ValueError if LINE length is not in 1..200.
    """
    if not (1 <= len(LINE) <= 200):
        raise ValueError(f"LINE length {len(LINE)} not in valid range 1..200")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return out_path


def main() -> None:
    out_path = write_entry("/output")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    main()