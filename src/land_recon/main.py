import argparse
import pandas as pd
from .cleaner import clean_dataframe
from .matcher import reconcile
from .report import write_excel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--left', required=True)
    parser.add_argument('--right', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()

    left_df = clean_dataframe(pd.read_csv(args.left))
    right_df = clean_dataframe(pd.read_csv(args.right))
    result = reconcile(left_df, right_df)
    write_excel(result, args.output)
    print(f'Report generated: {args.output}')


if __name__ == '__main__':
    main()