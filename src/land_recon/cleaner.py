import pandas as pd
from .config import AREA_UNIT_TO_ACRE

NAME_MAP = {
    'rama': 'ram',
    'shivaji': 'shivajee',
    'patil ': 'patil',
    'mahadeo': 'mahadev',
    'vishnoo': 'vishnu',
    'ramesh': 'ramेश',
}


def normalize_text(value):
    if pd.isna(value):
        return ''
    text = str(value).strip().lower()
    for k, v in NAME_MAP.items():
        text = text.replace(k, v)
    return ' '.join(text.split())


def to_acres(area, unit):
    if pd.isna(area) or pd.isna(unit):
        return None
    unit = normalize_text(unit)
    factor = AREA_UNIT_TO_ACRE.get(unit)
    if factor is None:
        return None
    return float(area) * factor


def clean_dataframe(df):
    df = df.copy()
    df.columns = [c.strip().lower() for c in df.columns]
    if 'owner_name' in df.columns:
        df['owner_name_clean'] = df['owner_name'].apply(normalize_text)
    if 'survey_no' in df.columns:
        df['survey_no_clean'] = df['survey_no'].astype(str).str.strip().str.lower()
    if 'gat_no' in df.columns:
        df['gat_no_clean'] = df['gat_no'].astype(str).str.strip().str.lower()
    if 'area' in df.columns and 'unit' in df.columns:
        df['area_acres'] = df.apply(lambda r: to_acres(r['area'], r['unit']), axis=1)
    return df