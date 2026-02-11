import pandas as pd
from fastapi import APIRouter

from api.schemas import AppointmentInput, PredictionOutput
from src.predict import no_show_business_pipeline
from api.db_ops import save_prediction_log

router = APIRouter()


@router.post("/predict")
def predict_no_show(data: AppointmentInput):

    input_df = pd.DataFrame([data.dict()])
    result_df = no_show_business_pipeline(input_df)

    prob = float(result_df["no_show_probability"][0])
    risk = result_df["risk_level"][0]
    action = result_df["recommended_action"][0]

    # ✅ Save input + prediction
    save_prediction_log(data.dict(), prob, risk, action)

    return {
        "no_show_probability": prob,
        "risk_level": risk,
        "recommended_action": action
    }
