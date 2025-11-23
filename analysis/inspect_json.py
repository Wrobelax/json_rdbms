"""
Script used for analysis of JSON file. The task claims that the file
is not valid and there is a necessity to process it.
"""

from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent

path = BASE_DIR / "data" / "task1_d.json"

# Inspecting JSON error
with open(path, 'r', encoding='utf-8') as f:
    try:
        data = json.load(f)
        print("JSON parsed successfully - valid file.")
    except json.JSONDecodeError as e:
        print("JSON decoding error:")
        print("Message:", e.msg)
        print("Line:", e.lineno)
        print("Column:", e.colno)