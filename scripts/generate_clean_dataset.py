#!/usr/bin/env python3
import json
import os
from data_utils import sanitize_dataset

root = os.path.dirname(os.path.dirname(__file__))
input_path = os.path.join(root, 'data', 'generated_dataset.json')
output_path = os.path.join(root, 'data', 'clean_dataset.json')

if not os.path.exists(input_path):
    print('No generated dataset found. Run scripts/generate_dataset.js first or place CSVs in repo root.')
    raise SystemExit(1)

with open(input_path, 'r', encoding='utf8') as f:
    raw = json.load(f)

cleaned = sanitize_dataset(raw)

with open(output_path, 'w', encoding='utf8') as f:
    json.dump(cleaned, f, indent=2)

print(f'Wrote clean dataset: movies={len(cleaned.get("movies", []))}, music={len(cleaned.get("music", []))}, products={len(cleaned.get("products", []))}')