"""The Honest Excuse: one line, written to the output directory."""

import os

LINE = (
    "I actually finished it on Tuesday, then spent three days "
    "afraid to open it in case I hadn't."
)


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def confession():
    # The whole entry: finished early, feared for three days.
    return LINE


def main():
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(confession() + "\n")


if __name__ == "__main__":
    main()
