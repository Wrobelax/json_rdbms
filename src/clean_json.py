"""
Script for generating corrected JSON file.
"""

import json
from parser import load_and_fix_json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

input_path = BASE_DIR / "data" / "task1_d.json"
output_path = BASE_DIR / "output" / "cleaned.json"

# Data load and fix
data = load_and_fix_json(input_path)

# Saving fixed JSON file
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Cleaned data saved to {output_path}, number of lines: {len(data)}")