# A roast for a router whose range ends at arm's length.
import os
from pathlib import Path

LINE = "My router only works when I stand beside it holding my laptop like an offering, so I'm not the customer — I'm the unpaid antenna."


def emit_line() -> None:
    # The offering ritual, preserved as a single output line.
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_line()
