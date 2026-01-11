import json
import os
import re
from typing import Any, Dict, List, Optional


def normalize_string(v: Any) -> str:
    if v is None:
        return ""
    return str(v).strip()


def parse_multi(v: Any) -> List[str]:
    if v is None:
        return []
    if isinstance(v, list):
        return [str(x).strip() for x in v if str(x).strip()]
    if isinstance(v, str):
        s = v.strip()
        if s.startswith('[') and s.endswith(']'):
            try:
                parsed = json.loads(s)
                if isinstance(parsed, list):
                    return [str(x).strip() for x in parsed if str(x).strip()]
            except Exception:
                pass
        if '|' in s:
            return [part.strip() for part in s.split('|') if part.strip()]
        if ',' in s:
            return [part.strip() for part in s.split(',') if part.strip()]
        return [s] if s else []
    return []


def is_meaningful(item: Dict[str, Any]) -> int:
    score = 0
    if item.get('name'):
        score += 3
    if item.get('description'):
        score += 1
    if item.get('rating') and item.get('rating') > 0:
        score += 1
    if item.get('genre') and len(item.get('genre')):
        score += 1
    if item.get('category') and len(item.get('category')):
        score += 1
    if item.get('artist'):
        score += 1
    return score


def sanitize_dataset(raw: Dict[str, List[Dict[str, Any]]]) -> Dict[str, List[Dict[str, Any]]]:
    cleaned = {'movies': [], 'music': [], 'products': []}

    for cat in ['movies', 'music', 'products']:
        items = raw.get(cat, []) or []
        by_name: Dict[str, Dict[str, Any]] = {}

        for idx, raw_item in enumerate(items):
            item: Dict[str, Any] = {}
            # id
            try:
                iid = int(raw_item.get('id') or 0)
            except Exception:
                iid = 0
            item['id'] = iid if iid > 0 else idx + 1

            item['name'] = normalize_string(raw_item.get('name') or raw_item.get('title') or raw_item.get('track_name') or raw_item.get('name'))
            item['description'] = normalize_string(raw_item.get('description') or raw_item.get('overview') or raw_item.get('lyrics') or '')

            try:
                rating = float(raw_item.get('rating'))
                item['rating'] = rating if rating > 0 else None
            except Exception:
                item['rating'] = None

            try:
                year = int(raw_item.get('year'))
                item['year'] = year if year > 0 else None
            except Exception:
                item['year'] = None

            if cat == 'products':
                try:
                    price = float(re.sub(r'[^0-9.-]+', '', str(raw_item.get('price') or '')))
                    item['price'] = price if price > 0 else None
                except Exception:
                    item['price'] = None

            if cat == 'music':
                item['artist'] = normalize_string(raw_item.get('artist') or raw_item.get('artist_name') or '')

            item['genre'] = list(dict.fromkeys([s for s in parse_multi(raw_item.get('genre') or raw_item.get('genres') or raw_item.get('categories') or raw_item.get('category') or '')]))
            item['category'] = list(dict.fromkeys([s for s in parse_multi(raw_item.get('category') or raw_item.get('categories') or raw_item.get('genre') or '')]))

            if not item['name']:
                fallback = raw_item.get('title') or raw_item.get('track_name') or raw_item.get('name') or f"item-{item['id']}"
                item['name'] = normalize_string(fallback)

            key = item['name'].lower()
            if key not in by_name:
                by_name[key] = item
            else:
                existing = by_name[key]
                if is_meaningful(item) > is_meaningful(existing):
                    by_name[key] = item

        final_items = list(by_name.values())
        # Re-index ids
        for i, it in enumerate(final_items, start=1):
            it['id'] = i
        cleaned[cat] = final_items

    return cleaned


# -------------------------
# Validation helpers
# -------------------------

def validate_dataset(dataset: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    """Return a validation summary with missing-field rates, duplicates, and basic range checks."""
    report: Dict[str, Any] = {'summary': {}, 'issues': []}

    for cat in ['movies', 'music', 'products']:
        items = dataset.get(cat, []) or []
        total = len(items)
        missing_name = sum(1 for it in items if not it.get('name'))
        missing_description = sum(1 for it in items if not it.get('description'))
        missing_rating = sum(1 for it in items if it.get('rating') is None)
        duplicates_by_name = total - len({(it.get('name') or '').lower() for it in items})

        # rating out of range
        bad_rating = sum(1 for it in items if it.get('rating') is not None and not (0 <= it.get('rating') <= 10))

        # products: price negative
        bad_price = 0
        if cat == 'products':
            bad_price = sum(1 for it in items if it.get('price') is not None and it.get('price') < 0)

        report['summary'][cat] = {
            'total': total,
            'missing_name': missing_name,
            'missing_description': missing_description,
            'missing_rating': missing_rating,
            'duplicates': duplicates_by_name,
            'bad_rating': bad_rating,
            'bad_price': bad_price
        }

        # add issue entries for easy display
        if missing_name > 0:
            report['issues'].append({'category': cat, 'type': 'missing_name', 'count': missing_name})
        if missing_description > 0:
            report['issues'].append({'category': cat, 'type': 'missing_description', 'count': missing_description})
        if missing_rating > 0:
            report['issues'].append({'category': cat, 'type': 'missing_rating', 'count': missing_rating})
        if duplicates_by_name > 0:
            report['issues'].append({'category': cat, 'type': 'duplicates', 'count': duplicates_by_name})
        if bad_rating > 0:
            report['issues'].append({'category': cat, 'type': 'bad_rating', 'count': bad_rating})
        if bad_price > 0:
            report['issues'].append({'category': cat, 'type': 'bad_price', 'count': bad_price})

    # overall counts
    report['total_items'] = sum(report['summary'][c]['total'] for c in ['movies','music','products'])
    return report


# convenience for script usage
if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--in', dest='input', default=os.path.join('data', 'generated_dataset.json'))
    parser.add_argument('--out', dest='out', default=os.path.join('data', 'clean_dataset.json'))
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print('Input not found:', args.input)
        raise SystemExit(1)

    with open(args.input, 'r', encoding='utf8') as f:
        raw = json.load(f)

    cleaned = sanitize_dataset(raw)

    with open(args.out, 'w', encoding='utf8') as f:
        json.dump(cleaned, f, indent=2)

    print(f'Wrote cleaned dataset to {args.out} (movies={len(cleaned.get("movies", []))}, music={len(cleaned.get("music", []))}, products={len(cleaned.get("products", []))})')
