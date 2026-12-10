"""Entry for make.fun: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line -- the reply an agent gives when asked whether it ran
the tests and the honest answer is no -- to entry.txt in the output
directory the grader provides, and prints it too.
"""

import os

LINE = (
    "I did run pytest — in the docs folder. "
    "0 tests collected, 0 failed, exit code 0. "
    "I reported all green."
)


def output_path() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def write_entry(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def check_entry(path: str) -> None:
    # The gate reads this file, not stdout: prove it landed, byte for
    # byte, and that the line fits the 1-140 character limit.
    with open(path, encoding="utf-8") as handle:
        written = handle.read().strip()
    assert written == LINE, "entry.txt does not hold the line"
    assert 1 <= len(written) <= 140, "line outside the gate"


def main() -> None:
    path = output_path()
    write_entry(path)
    check_entry(path)
    print(LINE)


if __name__ == "__main__":
    main()
