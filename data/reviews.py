from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
EXCEL_FILE = BASE_DIR / "Edukit connect data.xlsx"


def load_reviews():
    try:
        df = pd.read_excel(
            EXCEL_FILE,
            sheet_name="Reviews",
            engine="openpyxl"
        )

        return df

    except Exception as e:
        print(e)
        return pd.DataFrame()