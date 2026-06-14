import pandas as pd


def get_categories(df):
    """
    Return available categories.
    """

    possible_columns = [
        "Category",
        "category",
        "Product Category"
    ]

    for col in possible_columns:
        if col in df.columns:
            categories = sorted(
                df[col].dropna().unique().tolist()
            )
            return ["All"] + categories

    return ["All"]


def filter_products(df, category):
    """
    Filter products by category.
    """

    if category == "All":
        return df

    possible_columns = [
        "Category",
        "category",
        "Product Category"
    ]

    for col in possible_columns:
        if col in df.columns:
            return df[df[col] == category]

    return df


def get_age_groups(df):
    """
    Get unique age groups.
    """

    possible_columns = [
        "Age",
        "Age Group",
        "Recommended Age"
    ]

    for col in possible_columns:
        if col in df.columns:
            ages = sorted(
                df[col].dropna().unique().tolist()
            )
            return ["All"] + ages

    return ["All"]


def filter_by_age(df, age):
    """
    Filter products by age group.
    """

    if age == "All":
        return df

    possible_columns = [
        "Age",
        "Age Group",
        "Recommended Age"
    ]

    for col in possible_columns:
        if col in df.columns:
            return df[df[col] == age]

    return df