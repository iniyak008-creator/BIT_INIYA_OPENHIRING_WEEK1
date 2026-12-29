items = {"integer": 12, "float": 12.5, "string": "Zoho challenge", "boolean": True, "list": [1, 2], "tuple": (1, 2), "set": {1, 2}, "dictionary": {"a": 1}}
for name, value in items.items():
    print(f"{name}: {value} ({type(value).__name__})")
