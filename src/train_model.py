import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import GaussianNB

from src.data_engg import feature_engineering
from src.preprocessing import build_preprocessing_pipeline


def train_no_show_model():
    """
    Training pipeline for Medical Appointment No-Show Prediction:
    - Feature engineering
    - Preprocessing
    - Train multiple models
    - Save ONLY Logistic Regression model (to avoid overfitting)
    """

    # --------------------------------------------------
    # 1. Load + Feature Engineering
    # --------------------------------------------------
    df = feature_engineering()
    print("📥 Data loaded + feature engineering completed:", df.shape)

    # --------------------------------------------------
    # 2. Preprocessing
    # --------------------------------------------------
    preprocessor, X, y = build_preprocessing_pipeline(df)

    # --------------------------------------------------
    # 3. Train-Test Split
    # --------------------------------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # --------------------------------------------------
    # 4. Apply preprocessing
    # --------------------------------------------------
    X_train_processed = preprocessor.fit_transform(X_train)
    X_test_processed = preprocessor.transform(X_test)

    # --------------------------------------------------
    # 5. Define models
    # --------------------------------------------------
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=200, random_state=42),
        "Naive Bayes": GaussianNB()
    }

    results = []
    logistic_model = None

    # --------------------------------------------------
    # 6. Train & Evaluate models
    # --------------------------------------------------
    for name, model in models.items():
        print(f"\n🚀 Training {name}...")

        model.fit(X_train_processed, y_train)

        y_pred = model.predict(X_test_processed)

        if hasattr(model, "predict_proba"):
            y_prob = model.predict_proba(X_test_processed)[:, 1]
            roc_auc = roc_auc_score(y_test, y_prob)
        else:
            roc_auc = 0

        accuracy = accuracy_score(y_test, y_pred)

        results.append({
            "Model": name,
            "Accuracy": round(accuracy, 4),
            "ROC_AUC": round(roc_auc, 4)
        })

        print(f"📊 Accuracy: {accuracy:.4f}")
        print(f"📈 ROC-AUC: {roc_auc:.4f}")
        print("📄 Classification Report:\n")
        print(classification_report(y_test, y_pred))

        # Save Logistic Regression model reference
        if name == "Logistic Regression":
            logistic_model = model

    # --------------------------------------------------
    # 7. Model Comparison Summary
    # --------------------------------------------------
    results_df = pd.DataFrame(results)
    print("\n🏆 Model Comparison Summary:")
    print(results_df)

    # --------------------------------------------------
    # 8. Save ONLY Logistic Regression Model
    # --------------------------------------------------
    os.makedirs("models", exist_ok=True)

    joblib.dump(logistic_model, "models/logistic_no_show_model.pkl")
    joblib.dump(preprocessor, "models/preprocessor.pkl")

    print("\n💾 Logistic Regression model saved as: models/logistic_no_show_model.pkl")
    print("💾 Preprocessor saved as: models/preprocessor.pkl")

    return logistic_model, preprocessor, results_df


if __name__ == "__main__":
    train_no_show_model()
