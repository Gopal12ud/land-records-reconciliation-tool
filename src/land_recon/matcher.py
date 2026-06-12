import pandas as pd
from rapidfuzz import fuzz


def parcel_key(row):
    survey = row.get('survey_no_clean', '')
    gat = row.get('gat_no_clean', '')
    if survey and survey != 'nan':
        return f'survey:{survey}'
    if gat and gat != 'nan':
        return f'gat:{gat}'
    return ''


def confidence_label(score):
    if score >= 95:
        return 'Very High'
    if score >= 85:
        return 'High'
    if score >= 70:
        return 'Medium'
    return 'Low'


def conflict_flags(left_row, right_row):
    flags = []
    if left_row.get('owner_name_clean', '') != right_row.get('owner_name_clean', ''):
        flags.append('owner_name_mismatch')
    la = left_row.get('area_acres')
    ra = right_row.get('area_acres')
    if pd.notna(la) and pd.notna(ra):
        diff = abs(la - ra)
        if diff > 0.10:
            flags.append('major_area_mismatch')
        elif diff > 0.03:
            flags.append('minor_area_mismatch')
    return ', '.join(flags) if flags else 'none'


def final_score(id_match, name_score, area_gap):
    score = 0
    if id_match:
        score += 55
    score += name_score * 0.35
    score += max(0, 10 - min(area_gap * 10, 10))
    return round(min(score, 100), 2)


def reconcile(left_df, right_df):
    rows = []
    right_records = right_df.to_dict('records')
    used_right = set()

    for _, left_row in left_df.iterrows():
        best = None
        best_idx = None
        best_score = -1

        left_key = parcel_key(left_row)
        for idx, right_row in enumerate(right_records):
            if idx in used_right:
                continue
            right_key = parcel_key(right_row)
            id_match = bool(left_key and right_key and left_key == right_key)
            name_score = fuzz.token_set_ratio(
                left_row.get('owner_name_clean', ''),
                right_row.get('owner_name_clean', '')
            )
            la = left_row.get('area_acres')
            ra = right_row.get('area_acres')
            area_gap = abs(la - ra) if pd.notna(la) and pd.notna(ra) else 1.0
            score = final_score(id_match, name_score, area_gap)
            if score > best_score:
                best_score = score
                best = right_row
                best_idx = idx

        if best is None:
            continue

        rows.append({
            'left_owner': left_row.get('owner_name'),
            'right_owner': best.get('owner_name'),
            'left_survey_no': left_row.get('survey_no'),
            'right_survey_no': best.get('survey_no'),
            'left_gat_no': left_row.get('gat_no'),
            'right_gat_no': best.get('gat_no'),
            'match_score': best_score,
            'confidence_label': confidence_label(best_score),
            'conflict_flags': conflict_flags(left_row, best),
        })
        used_right.add(best_idx)

    return pd.DataFrame(rows)