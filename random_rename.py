# Randomly rename files in a folder (keeping extensions).
import sys, pathlib, random, string

def random_name(length: int = 8) -> str:
    chars = string.ascii_lowercase + string.digits
    return "".join(random.choice(chars) for _ in range(length))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python random_rename.py FOLDER")
        raise SystemExit(1)
    root = pathlib.Path(sys.argv[1])
    if not root.is_dir():
        raise SystemExit(f"Not a folder: {root}")
    files = [p for p in root.iterdir() if p.is_file()]
    for p in files:
        new = p.with_name(random_name() + p.suffix)
        while new.exists():
            new = p.with_name(random_name() + p.suffix)
        p.rename(new)
        print("Renamed", p.name, "->", new.name)
