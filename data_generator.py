import random
import pandas as pd

FIRST_NAMES = [
    'Ram', 'Rama', 'Shivaji', 'Shivajee', 'Suresh', 'Ganesh',
    'Mahadev', 'Mahadeo', 'Vishnu', 'Vishnoo', 'Ramesh', 'Ramu'
]
LAST_NAMES = ['Patil', 'Pawar', 'More', 'Jadhav', 'Shinde', 'Kale', 'Chavan', 'Deshmukh']
UNITS = ['acre', 'guntha', 'hectare']


def maybe_variant(name):
    variants = {
        'Ram': 'Rama', 'Rama': 'Ram', 'Shivaji': 'Shivajee', 'Shivajee': 'Shivaji',
        'Mahadev': 'Mahadeo', 'Mahadeo': 'Mahadev',
        'Vishnu': 'Vishnoo', 'Vishnoo': 'Vishnu',
        'Ramesh': 'Ramu', 'Ramu': 'Ramesh'
    }
    return variants.get(name, name)


def area_for_unit(base_acre, unit):
    if unit == 'acre':
        return round(base_acre, 2)
    if unit == 'guntha':
        return round(base_acre * 40, 2)
    if unit == 'hectare':
        return round(base_acre / 2.47105, 3)
    return base_acre


def make_record(i, mutate=False):
    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)
    owner = f'{first} {last}'
    survey_no = str(100 + i)
    gat_no = str(200 + i) if i % 3 == 0 else ''
    base_acre = round(random.uniform(0.4, 3.5), 2)
    unit = random.choice(UNITS)
    area = area_for_unit(base_acre, unit)

    if mutate:
        owner = f"{maybe_variant(first)} {last}"
        if random.random() < 0.2:
            survey_no = ''
        if random.random() < 0.15:
            gat_no = ''
        unit = random.choice(UNITS)
        area = area_for_unit(base_acre + random.uniform(-0.08, 0.08), unit)

    return {
        'owner_name': owner,
        'survey_no': survey_no,
        'gat_no': gat_no,
        'area': area,
        'unit': unit,
    }


def generate_pair(rows=2000, seed=42):
    random.seed(seed)
    left = [make_record(i, mutate=False) for i in range(rows)]
    right = [make_record(i, mutate=True) for i in range(rows)]
    return pd.DataFrame(left), pd.DataFrame(right)


if __name__ == '__main__':
    left, right = generate_pair()
    left.to_csv('source_a_large.csv', index=False)
    right.to_csv('source_b_large.csv', index=False)
    print('Generated source_a_large.csv and source_b_large.csv')