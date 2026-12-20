from __future__ import annotations

import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def get_splits():
    """Return deterministic, stratified train (60%), validation (20%) and test (20%) splits."""
    X, y = load_digits(return_X_y=True)
    X_dev, X_test, y_dev, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    X_train, X_val, y_train, y_val = train_test_split(
        X_dev, y_dev, test_size=0.25, random_state=42, stratify=y_dev
    )
    return dict(X_train=X_train, y_train=y_train, X_val=X_val,
                y_val=y_val, X_test=X_test, y_test=y_test)


def make_model(c=1.0):
    return make_pipeline(StandardScaler(), LogisticRegression(C=c, max_iter=2000, random_state=42))


def predict_digit(model, pixels):
    array = np.asarray(pixels, dtype=float)
    if array.shape not in ((64,), (8, 8)):
        raise ValueError("Provide exactly 64 pixels or an 8 by 8 image.")
    if not np.isfinite(array).all() or (array < 0).any() or (array > 16).any():
        raise ValueError("Pixel values must be finite numbers between 0 and 16.")
    data = array.reshape(1, 64)
    digit = int(model.predict(data)[0])
    probabilities = dict(zip(map(int, model.classes_), map(float, model.predict_proba(data)[0])))
    return digit, probabilities
