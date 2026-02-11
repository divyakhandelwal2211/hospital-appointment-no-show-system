from pydantic import BaseModel


# -------------------------------
# Input Schema (User Input)
# -------------------------------
class AppointmentInput(BaseModel):
    Gender: str
    Age: int
    Neighbourhood: str
    Scholarship: int
    Hipertension: int
    Diabetes: int
    Alcoholism: int
    Handcap: int
    SMS_received: int
    WaitingDays: int


# -------------------------------
# Output Schema (Prediction Result)
# -------------------------------
class PredictionOutput(BaseModel):
    no_show_probability: float
    risk_level: str
    recommended_action: str
