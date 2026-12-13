"""Green Dot, Hostage Calendar — one line to the boss, never sent."""

import os

ENTRY = (
    "My green dot doesn't mean I'm free — it means Teams hasn't caught on "
    "that I'm in the meeting you booked to ask why my calendar looks like "
    "a hostage note."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
