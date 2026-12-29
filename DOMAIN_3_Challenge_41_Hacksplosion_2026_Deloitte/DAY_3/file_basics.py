from pathlib import Path
current = Path.cwd()
print("Current directory:", current)
print("Items in this directory:")
for item in sorted(current.iterdir()):
    kind = "Folder" if item.is_dir() else "File"
    print(f"{kind}: {item.name}")
