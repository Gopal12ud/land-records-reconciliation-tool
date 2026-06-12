import pandas as pd
from land_recon.cleaner import clean_dataframe
from land_recon.matcher import reconcile


def test_exact_match_by_survey_number():
    left = pd.DataFrame([
        {'owner_name': 'Ram Patil', 'survey_no': '101', 'gat_no': '', 'area': 1, 'unit': 'acre'}
    ])
    right = pd.DataFrame([
        {'owner_name': 'Rama Patil', 'survey_no': '101', 'gat_no': '', 'area': 40, 'unit': 'guntha'}
    ])
    result = reconcile(clean_dataframe(left), clean_dataframe(right))
    assert result.iloc[0]['confidence_label'] in ['Very High', 'High']


def test_fuzzy_match_when_identifier_missing():
    left = pd.DataFrame([
        {'owner_name': 'Shivaji More', 'survey_no': '', 'gat_no': '', 'area': 2, 'unit': 'acre'}
    ])
    right = pd.DataFrame([
        {'owner_name': 'Shivajee More', 'survey_no': '', 'gat_no': '', 'area': 2, 'unit': 'acre'}
    ])
    result = reconcile(clean_dataframe(left), clean_dataframe(right))
    row = result.iloc[0]
    assert row['match_score'] >= 40
    assert row['confidence_label'] in ['Low', 'Medium', 'High', 'Very High']