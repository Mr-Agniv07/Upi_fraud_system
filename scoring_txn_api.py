
from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()



class Transaction(BaseModel):
    transaction_id: str
    amount: float
    location: str
    payer_id: str
    payee_id: str
    timestamp: str
    device: str



@app.get("/")

def home():
    return {"message": "Welcome to the Scoring service API!"}


@app.post("/score")

def score_transaction(txn: Transaction):

    score = min(txn.amount / 100000.0 , 1.0)
    decision = "fraud" if score > 0.5 else "legit"

    return {
        "transaction_id": txn.transaction_id,
        "score": score,
        "decision": decision
    }

