from pathlib import Path
import os

TEXT = "My router only works when I stand beside it holding my laptop like an offering, so I'm not the customer — I'm the unpaid antenna."

def main():
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
