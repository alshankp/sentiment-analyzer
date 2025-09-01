from fastapi import FastAPI
from pydantic import BaseModel
from app.model import analyze_text

app = FastAPI()

class InputText(BaseModel):
    text: str

@app.post("/predict")
def predict(input: InputText):
    return analyze_text(input.text)
