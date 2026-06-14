import pandas as pd


def search_products(df, keyword):
    """
    Search products by keyword.
    Searches all text columns.
    """

    if keyword is None or keyword.strip() == "":
        return df

    keyword = keyword.lower()

    mask = df.astype(str).apply(
        lambda col: col.str.lower().str.contains(
            keyword,
            na=False
        )
    ).any(axis=1)

    return df[mask]