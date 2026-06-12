Land Records Reconciliation Tool
A Python project for reconciling messy land parcel records from two different data sources using exact and fuzzy matching, with an Excel-based review workflow.

Overview
Land records in India often exist in multiple systems (survey office exports, private trackers, old spreadsheets) with inconsistent formatting and partial updates. Owner names may be spelled differently, survey/gat numbers can be missing, and areas are stored in mixed units like acre, guntha, and hectare. This repository implements a reproducible reconciliation pipeline to compare two such datasets and produce a confidence-scored, human-reviewable report.

The project is intentionally small and focused so it can be used as:

A portfolio project for data engineering / backend roles

A prototype for land‑tech / infra‑tech workflows

A teaching example for pandas + RapidFuzz + pytest

Features
Ingests two CSV files representing separate land-record sources.

Normalizes owner names, survey/gat identifiers, and land area units.

Combines exact identifier matching with fuzzy owner-name matching (RapidFuzz).

Computes a numeric match score (0–100) and a human-readable confidence label (Very High, High, Medium, Low).

Flags potential conflicts such as minor_area_mismatch, major_area_mismatch, or owner_name_mismatch.

Exports a formatted Excel report with color-coded confidence levels for fast manual review.

Includes pytest-based tests for core matching scenarios.

Tech Stack
Python 3.10+

pandas – data loading and transformation

RapidFuzz – fuzzy string matching for owner names

openpyxl – Excel report creation and styling

pytest – automated testing framework

Project Structure
text
Land Records Reconciliation Tool/
├── README.md
├── requirements.txt
├── data_generator.py
├── source_a.csv
├── source_b.csv
├── source_a_large.csv        # generated
├── source_b_large.csv        # generated
├── output_report.xlsx        # generated
├── src/
│   ├── __init__.py
│   └── land_recon/
│       ├── __init__.py
│       ├── cleaner.py
│       ├── config.py
│       ├── main.py
│       ├── matcher.py
│       └── report.py
└── tests/
    └── test_matcher.py
Core Workflow
1. Data loading
The tool expects two CSV inputs (left and right) representing different views of the same set of land parcels—for example, a government 7/12 export vs. an internal tracking sheet. Required columns:

owner_name

survey_no

gat_no

area

unit (e.g. acre, guntha, hectare)

2. Cleaning & normalization
Both datasets go through a normalization step before matching:

Column names are lower‑cased and stripped.

Owner names are cleaned (trim, lowercase, common variant replacements).

Survey and gat numbers are standardized into clean string keys.

Land area is converted into acres using a shared unit conversion map.

This reduces noise and makes fuzzy matching more reliable on real-world data.

3. Matching & scoring
Matching combines parcel identifiers and fuzzy owner-name similarity:

A parcel key is derived from survey_no or gat_no when available.

For each left row, candidate right rows are evaluated on:

Identifier match (survey/gat equality)

Fuzzy owner-name score using RapidFuzz token_set_ratio

Normalized area gap in acres

These components are combined into a final score between 0 and 100. Higher scores indicate stronger evidence that the two records refer to the same parcel. The score is mapped to a confidence label:

95–100 → Very High

85–94 → High

70–84 → Medium

below 70 → Low

4. Conflict detection
For each chosen match, the tool emits conflict flags to highlight risky rows:

owner_name_mismatch – cleaned owner names differ.

minor_area_mismatch – small but non-trivial area difference.

major_area_mismatch – large area difference; likely data issue.

Operators can filter on these flags in Excel to build a manual review queue.

5. Excel reporting
The final reconciliation result is exported as output_report.xlsx with:

Dark-blue header row with bold white font.

Row background colors based on confidence_label:

Green-ish for higher confidence

Yellow for medium

Light red for low confidence

Auto-sized columns for better readability.

The report can be opened directly in Excel for filtering, sorting, and field validation.

Sample Output
A typical row in the generated report looks like this (simplified):

left_owner	right_owner	left_survey_no	right_survey_no	match_score	confidence_label	conflict_flags
Shivaji More	Shivajee More			45.0	Low	none
In real datasets, many rows will have higher scores where identifiers and areas align strongly; low-confidence rows act as a “needs review” queue for human checking.

Installation
Create and activate a virtual environment, then install dependencies.

bash
python -m venv .venv
Windows PowerShell:

powershell
.venv\Scripts\Activate
Install Python packages:

bash
pip install -r requirements.txt
Generating Synthetic Data
The repository includes a synthetic data generator that produces realistic 2,000-row CSVs with name variants, missing identifiers, and mixed units.

bash
python data_generator.py
This will create:

source_a_large.csv

source_b_large.csv

Running the Reconciliation
Run the main entrypoint against the generated data:

bash
python -m src.land_recon.main --left source_a_large.csv --right source_b_large.csv --output output_report.xlsx
On success, the console prints:

text
Report generated: output_report.xlsx
and the Excel file appears in the project root.

You can also run it on your own CSVs by pointing --left and --right to your files with the required columns.

Running Tests
Tests use pytest. With the src layout, set PYTHONPATH and run:

powershell
$env:PYTHONPATH="src"
pytest
Typical green run:

text
collected 2 items

tests\test_matcher.py ..                           [100%]

2 passed in ~1.2s
Possible Extensions
Some ideas for future work and interview discussion:

Support for Marathi script and richer transliteration rules.

Ownership-change detection and mutation tracking logic.

A Streamlit UI for browser-based uploads and result preview.

A summary sheet in Excel with aggregated stats (e.g., counts per confidence bucket).

Scheduling / batch processing for daily or weekly reconciliation.

Expanded test suite with property-based tests and fixtures.

About this project
This project was built to model real land-record cleanup work and to demonstrate:

Comfort with Python data tooling (pandas, openpyxl).

Practical fuzzy matching using RapidFuzz.

Basic domain modeling for land/parcel workflows.

Test-driven development with pytest.

It is suitable for showcasing in a portfolio, attaching to a CV, or sharing in a GitHub profile as a focused, real-world data engineering mini-project.