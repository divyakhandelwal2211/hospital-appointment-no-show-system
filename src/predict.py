import pandas as pd
import joblib


# --------------------------------------------------
# STEP 1: Predict No-Show probability (ML work)
# --------------------------------------------------
def predict_no_show_probability(input_df: pd.DataFrame):
    """
    Predict appointment no-show probability using saved Logistic Regression model
    """

    # Load trained model & preprocessor
    model = joblib.load("models/logistic_no_show_model.pkl")
    preprocessor = joblib.load("models/preprocessor.pkl")

    # Apply preprocessing
    X_processed = preprocessor.transform(input_df)

    # Predict no-show probability (class = 1)
    no_show_prob = model.predict_proba(X_processed)[:, 1]

    return no_show_prob


# --------------------------------------------------
# STEP 2: Risk threshold logic (Business logic)
# --------------------------------------------------
def classify_risk(no_show_prob):
    if no_show_prob < 0.30:
        return "Low Risk"
    elif no_show_prob < 0.60:
        return "Medium Risk"
    else:
        return "High Risk"



def hospital_action(risk_level):
    if risk_level == "Low Risk":
        return "No action needed"
    elif risk_level == "Medium Risk":
        return "Send SMS reminder to patient"
    else:
        return "Immediate phone call + reschedule support"


def no_show_business_pipeline(input_df: pd.DataFrame):
    no_show_probs = predict_no_show_probability(input_df)

    results = []

    for prob in no_show_probs:
        risk = classify_risk(prob)
        action = hospital_action(risk)

        results.append({
            "no_show_probability": round(prob, 3),
            "risk_level": risk,
            "recommended_action": action
        })

    return pd.DataFrame(results)


if __name__ == "__main__":

    sample_patient = pd.DataFrame({
        "Gender": ["F"],
        "Age": [45],
        "Neighbourhood": ["Delhi"],
        "Scholarship": [1],
        "Hipertension": [0],
        "Diabetes": [1],
        "Alcoholism": [0],
        "Handcap": [0],
        "SMS_received": [0],
        "WaitingDays": [10]
    })

    output = no_show_business_pipeline(sample_patient)
    print(output)
