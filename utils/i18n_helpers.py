import re
from typing import Optional

def extract_currency_amount(text: str) -> Optional[float]:
    numeric_str = re.sub(r'[^\d.,\s٫٬]', '', text)
    numeric_str = numeric_str.replace(' ', '').replace('\u00a0', '')
    if ',' in numeric_str and '.' in numeric_str:
        if numeric_str.rindex(',') > numeric_str.rindex('.'):
            numeric_str = numeric_str.replace('.', '').replace(',', '.')
        else:
            numeric_str = numeric_str.replace(',', '')
    elif ',' in numeric_str:
        if numeric_str.count(',') == 1 and len(numeric_str.split(',')[1]) <= 2:
            numeric_str = numeric_str.replace(',', '.')
        else:
            numeric_str = numeric_str.replace(',', '')
    numeric_str = numeric_str.replace('٫', '.').replace('٬', '')
    try:
        return float(numeric_str)
    except ValueError:
        return None

def get_pseudo_locale_patterns() -> dict:
    return {
        'prefix': '[!!!',
        'suffix': '!!!]',
        'accents': 'ĥéļļö',
    }

def verify_pseudo_locale(text: str) -> dict:
    patterns = get_pseudo_locale_patterns()
    return {
        'has_prefix': patterns['prefix'] in text,
        'has_suffix': patterns['suffix'] in text,
        'has_accents': bool(re.search(r'[À-ž]', text)),
        'is_valid': all([
            patterns['prefix'] in text,
            patterns['suffix'] in text,
            bool(re.search(r'[À-ž]', text))
        ])
    }
