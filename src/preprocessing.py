import pandas as pd

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline


def build_preprocessing_pipeline(df: pd.DataFrame):

    """
    Returns:
        preprocessor (ColumnTransformer)
        X (features)
        y (target)
    """

    # ---------------------------
    # Separate target
    # ---------------------------
    X = df.drop("No_show", axis=1)
    y = df["No_show"]

    # ---------------------------
    # Column identification
    # ---------------------------
    categorical_cols = X.select_dtypes(include="object").columns.tolist()
    numerical_cols = X.select_dtypes(exclude="object").columns.tolist()

    # ---------------------------
    # Numerical pipeline
    # ---------------------------
    num_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="mean")),
        ("scaler", StandardScaler())
    ])

    # ---------------------------
    # Categorical pipeline
    # ---------------------------
    cat_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    # ---------------------------
    # Column Transformer
    # ---------------------------
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", num_pipeline, numerical_cols),
            ("cat", cat_pipeline, categorical_cols)
        ]
    )

    return preprocessor, X, y
