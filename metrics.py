"""
FinancialViz metrics.py — evaluation metrics for the classifier model.
"""

import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

FEATURE_COLS = [
    "ret_5d","ret_21d","ret_63d","ret_252d",
    "vol_21","vol_63","vol_252",
    "sharpe_21","sharpe_63","sharpe_252",
    "price_to_sma20","price_to_sma200","trend_slope",
    "rsi","vol_ratio","drawdown_63d",
]

def evaluate_classifier(model, df):
    """
    Evaluates the classifier on historical labeled data.
    Computes accuracy, precision, recall, and F1-score.
    """
    if model.clf is None or model.scaler is None:
        return {"error": "Model or scaler not trained/loaded."}

    # Use full historical validation matching training data preprocessing
    sub = df.dropna(subset=["label"]).copy()
    sub = sub[sub["label"] != "neutral"]
    sub[FEATURE_COLS] = sub[FEATURE_COLS].fillna(sub[FEATURE_COLS].median())
    sub = sub.dropna(subset=FEATURE_COLS)
    
    if sub.empty:
        return {"error": "No labeled data available for evaluation."}

    X = sub[FEATURE_COLS].values
    y_true = (sub["label"] == "outperform").astype(int).values
    
    # Scale and predict
    Xs = model.scaler.transform(X)
    y_pred = model.clf.predict(Xs)

    # Compute metrics
    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred, zero_division=0)
    rec = recall_score(y_true, y_pred, zero_division=0)
    f1 = f1_score(y_true, y_pred, zero_division=0)

    report = classification_report(y_true, y_pred, output_dict=True, zero_division=0)

    return {
        "accuracy": round(float(acc), 4),
        "precision": round(float(prec), 4),
        "recall": round(float(rec), 4),
        "f1_score": round(float(f1), 4),
        "support": int(len(y_true)),
        "detailed_report": report
    }