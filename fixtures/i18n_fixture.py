from dataclasses import dataclass
from typing import Dict, Literal

@dataclass
class LocaleConfig:
    code: str
    currency: str
    direction: Literal['ltr', 'rtl']
    timezone_id: str

LOCALE_CONFIGS: Dict[str, LocaleConfig] = {
    'en-US': LocaleConfig(code='en-US', currency='USD', direction='ltr', timezone_id='America/New_York'),
    'ar-AE': LocaleConfig(code='ar-AE', currency='AED', direction='rtl', timezone_id='Asia/Dubai'),
    'zh-CN': LocaleConfig(code='zh-CN', currency='CNY', direction='ltr', timezone_id='Asia/Shanghai'),
    'de-DE': LocaleConfig(code='de-DE', currency='EUR', direction='ltr', timezone_id='Europe/Berlin'),
    'he-IL': LocaleConfig(code='he-IL', currency='ILS', direction='rtl', timezone_id='Asia/Jerusalem'),
    'en-XA': LocaleConfig(code='en-XA', currency='USD', direction='ltr', timezone_id='America/New_York'),
}

def get_locale_config(locale_code: str) -> LocaleConfig:
    return LOCALE_CONFIGS.get(locale_code, LOCALE_CONFIGS['en-US'])

def get_rtl_locales() -> list[str]:
    return [code for code, config in LOCALE_CONFIGS.items() if config.direction == 'rtl']

def get_ltr_locales() -> list[str]:
    return [code for code, config in LOCALE_CONFIGS.items() if config.direction == 'ltr']
