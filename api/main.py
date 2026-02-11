from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router

app = FastAPI(
    title="Medical Appointment No-Show Prediction API",
    description="Predicts whether a patient will miss their appointment",
    version="1.0"
)

# ✅ CORS Fix (Must for Frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # frontend allowed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routes
app.include_router(router)


@app.get("/")
def home():
    return {"message": "API is running successfully!"}
