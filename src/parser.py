"""
Script for JSON file correction. After inspection of the given JSON File it was discovered that some data is in Ruby
hash format and needs to be transformed into proper JSON in order to be used.
"""

import json
import re

def ruby_hash_to_json_str(raw_text: str) -> str:
    # Swapping :symbol to "symbol"
    step1 = re.sub(r':(\w+)', r'"\1"', raw_text)

    # Swapping => to :
    step2 = step1.replace('=>', ':')

    return step2


def load_and_fix_json(path: str):
    with open(path, 'r', encoding='utf-8') as f:
        raw = f.read()

    fixed = ruby_hash_to_json_str(raw)

    try:
        data = json.loads(fixed)
        return data
    except json.JSONDecodeError as e:
        print("JSON decoding error:")
        print("Message:", e.msg)
        print("Line:", e.lineno)
        print("Column:", e.colno)