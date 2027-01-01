"""Split the data, build and fit the model."""

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier


def split_data(X, y, test_size: float, seed: int | None):
    """Split the dataset into training and testing sets."""
    return train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=seed,
    )


def build_model(params: dict, seed: int | None):
    """Build an unfitted Random Forest model."""
    return RandomForestClassifier(
        n_estimators=params.get("n_estimators", 300),
        max_depth=params.get("max_depth", 15),
        random_state=seed,
    )


def fit_model(model, X_train, y_train):
    """Fit the model using training data."""
    model.fit(X_train, y_train)
    return model
