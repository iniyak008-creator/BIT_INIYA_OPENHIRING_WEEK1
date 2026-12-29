"""Supplementary, read-only file-navigation practice for Day 4."""
from pathlib import Path

current = Path.cwd()
print("Current working directory:")
print(current)

print("\nItems in this directory:")
for item in sorted(current.iterdir(), key=lambda path: path.name.lower()):
    kind = "Folder" if item.is_dir() else "File"
    print(f"{kind}: {item.name}")

print("\nParent directory:")
print(current.parent)
