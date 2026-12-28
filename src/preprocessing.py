"""
preprocessing.py
================
Reusable data-cleaning and preparation functions for the WIA1007 group
project. Import this module from any notebook:

    import sys, os
    sys.path.append(os.path.abspath('src'))   # adjust path if needed
    import preprocessing as pp

    df_clean = pp.load_raw_data('../data/raw/your_dataset.csv')
    df_clean = pp.drop_duplicates(df_clean)
    ...

TODO: Replace placeholders with functions your group actually needs.
"""

import numpy as np
import pandas as pd

RANDOM_STATE = 42  # fixed seed for reproducibility


# ---------------------------------------------------------------- loading ---

def load_raw_data(filepath: str, **read_kwargs) -> pd.DataFrame:
    """Load a raw dataset into a DataFrame.

    Supports CSV by default; pass engine-specific kwargs for other formats.
    """
    if str(filepath).endswith((".xlsx", ".xls")):
        return pd.read_excel(filepath, **read_kwargs)
    return pd.read_csv(filepath, **read_kwargs)


def save_processed_data(df: pd.DataFrame, filepath: str) -> None:
    """Save a cleaned DataFrame to data/processed/ as CSV."""
    df.to_csv(filepath, index=False)


# ------------------------------------------------------------- inspection ---

def overview(df: pd.DataFrame) -> dict:
    """Return a quick summary of the dataset (shape, dtypes, missing values).

    TODO: extend with what your group needs.
    """
    return {
        "shape": df.shape,
        "dtypes": df.dtypes.value_counts().to_dict(),
        "missing_values": df.isna().sum().to_dict(),
        "duplicated_rows": int(df.duplicated().sum()),
    }


# ---------------------------------------------------------------- cleaning ---

def drop_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove fully duplicated rows."""
    return df.drop_duplicates().reset_index(drop=True)


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Lowercase column names and replace spaces/odd characters with '_'.

    Example: 'Customer Age' -> 'customer_age'
    """
    df = df.copy()
    df.columns = (
        df.columns.str.strip().str.lower().str.replace(r"\W+", "_", regex=True)
    )
    return df


def handle_missing_values(
    df: pd.DataFrame,
    numeric_strategy: str = "median",
    categorical_strategy: str = "mode",
) -> pd.DataFrame:
    """Fill missing values in numeric columns (median/mean) and categorical
    columns (mode or 'unknown').

    TODO: adjust strategies after inspecting the actual data.
    """
    df = df.copy()
    numeric_cols = df.select_dtypes(include=np.number).columns
    categorical_cols = df.select_dtypes(exclude=np.number).columns

    for col in numeric_cols:
        if numeric_strategy == "median":
            df[col] = df[col].fillna(df[col].median())
        elif numeric_strategy == "mean":
            df[col] = df[col].fillna(df[col].mean())

    for col in categorical_cols:
        if categorical_strategy == "mode":
            df[col] = df[col].fillna(df[col].mode().iloc[0] if not df[col].mode().empty else "unknown")
        else:
            df[col] = df[col].fillna("unknown")

    return df


# -------------------------------------------------------- transformation ---

def encode_categoricals(df: pd.DataFrame, columns: list | None = None) -> pd.DataFrame:
    """One-hot encode categorical columns (all object columns if None)."""
    df = df.copy()
    if columns is None:
        columns = df.select_dtypes(include="object").columns.tolist()
    return pd.get_dummies(df, columns=columns, drop_first=True)


def scale_numeric(df: pd.DataFrame, columns: list | None = None) -> pd.DataFrame:
    """Standardize numeric columns (z-score) using only their own statistics.

    Note: for model training, prefer sklearn's StandardScaler fitted on the
    training split only (see notebook 04).
    """
    df = df.copy()
    if columns is None:
        columns = df.select_dtypes(include=np.number).columns.tolist()
    for col in columns:
        mean, std = df[col].mean(), df[col].std()
        df[col] = (df[col] - mean) / std if std else df[col]
    return df


# ----------------------------------------------------------------- splits ---

def train_test_split_frame(df: pd.DataFrame, target: str, test_size: float = 0.2):
    """Convenience wrapper around sklearn's train_test_split with a fixed seed.

    Returns X_train, X_test, y_train, y_test.
    """
    from sklearn.model_selection import train_test_split

    X = df.drop(columns=[target])
    y = df[target]
    return train_test_split(
        X, y, test_size=test_size, random_state=RANDOM_STATE, stratify=y
    )
