import os
from pathlib import Path

ENTRY = "My smart lock updated overnight, decided I don't live here anymore, and I spent the morning negotiating with my own front door."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY))

if __name__ == "__main__":
    main()
