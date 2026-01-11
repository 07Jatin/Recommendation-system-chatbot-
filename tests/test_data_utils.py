import json
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data_utils import validate_dataset


def test_validate_products_bad_price_and_missing_and_duplicates():
    ds = {
        'movies': [],
        'music': [],
        'products': [
            {'id': 1, 'name': '', 'description': '', 'rating': 9, 'price': -10},
            {'id': 2, 'name': 'Product2', 'description': 'Desc', 'rating': None, 'price': 100},
            {'id': 3, 'name': 'Product2', 'description': 'Desc2', 'rating': 5, 'price': 50},
        ]
    }
    report = validate_dataset(ds)

    # bad price detected
    assert report['summary']['products']['bad_price'] == 1

    # duplicate detection
    assert report['summary']['products']['duplicates'] >= 1

    # missing name reported
    assert any(i['type'] == 'missing_name' and i['category'] == 'products' for i in report['issues'])
