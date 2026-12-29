# Topic: 2.1.5 Model serving (step 2: the API)
# Run: uv run uvicorn predict_api:app --app-dir stage-02/2.1.5-serving --port 8000
# Use case: other apps (booking site) call this API to get a cancel risk
# Needs: uv add fastapi uvicorn scikit-learn joblib  (run train_save.py first)

from contextlib import asynccontextmanager
from pathlib import Path

import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).parent / "cancel_model.joblib"
state: dict = {}  # holds the model in memory


@asynccontextmanager
async def lifespan(app: FastAPI):
    state["model"] = joblib.load(MODEL_PATH)  # load ONCE at startup, not per request
    yield
    state.clear()


app = FastAPI(title="Cancel Risk API", lifespan=lifespan)


class Booking(BaseModel):  # input is validated automatically
    lead_days: int = Field(ge=0, le=365)
    prev_cancels: int = Field(ge=0, le=20)


class Risk(BaseModel):
    cancel_probability: float
    will_cancel: bool
    model_version: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "model_loaded": "model" in state}


@app.post("/predict", response_model=Risk)
def predict(b: Booking) -> Risk:
    prob = float(state["model"].predict_proba([[b.lead_days, b.prev_cancels]])[0][1])
    return Risk(cancel_probability=round(prob, 3), will_cancel=prob >= 0.5, model_version="v1")
