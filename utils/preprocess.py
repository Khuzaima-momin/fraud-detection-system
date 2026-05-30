import pandas as pd
import numpy as np

def preprocess_transaction(
    data,
    le,
    threshold_large,
    columns
):

    df = pd.DataFrame([data])

    df["type"] = le.transform(df["type"])

    df["orig_balance_error"] = (
        df["oldbalanceOrg"]
        - df["newbalanceOrig"]
        - df["amount"]
    )

    df["dest_balance_error"] = (
        df["newbalanceDest"]
        - df["oldbalanceDest"]
        - df["amount"]
    )

    df["hour"] = df["step"] % 24

    df["day"] = df["step"] // 24

    df["amount_per_hour"] = (
        df["amount"] /
        (df["hour"] + 1)
    )

    df["balance_change_ratio"] = (
        abs(
            df["oldbalanceOrg"]
            - df["newbalanceOrig"]
        )
        /
        (df["oldbalanceOrg"] + 1)
    )

    df["dest_balance_ratio"] = (
        df["newbalanceDest"]
        /
        (df["oldbalanceDest"] + 1)
    )

    df["is_large_transaction"] = (
        df["amount"] > threshold_large
    ).astype(int)

    df["amount"] = np.log1p(df["amount"])

    df = df[columns]

    return df