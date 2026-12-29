"""Predict Titanic survival from one raw passenger record using a saved Pipeline."""

from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent / "models" / "titanic_pipeline.joblib"
FEATURE_COLUMNS = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]


def main() -> None:
    """Load the fitted Pipeline and predict for an illustrative passenger."""
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Fitted model not found at {MODEL_PATH}. Run sklearn_pipelines.ipynb first."
        )

    # Illustrative raw input: second-class passenger, female, age 31, no listed
    # siblings/spouses or parents/children aboard, fare 10.5, embarked at S.
    passenger = pd.DataFrame(
        [
            {
                "Pclass": 2,
                "Sex": "female",
                "Age": 31.0,
                "SibSp": 0,
                "Parch": 0,
                "Fare": 10.5,
                "Embarked": "S",
            }
        ],
        columns=FEATURE_COLUMNS,
    )

    model = joblib.load(MODEL_PATH)
    predicted_class = int(model.predict(passenger)[0])
    interpretation = "Survived" if predicted_class == 1 else "Did not survive"
    print(f"Predicted class: {predicted_class}")
    print(f"Interpretation: {interpretation}")
    print("This is an illustrative model prediction, not a verified historical fact.")


if __name__ == "__main__":
    main()
