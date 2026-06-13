
from fastapi import FastAPI
from pydantic import BaseModel
import time
import redis


r = redis.Redis(host = 'localhost', port = 6379, decode_responses = True)
WINDOW_SECONDS = 60


app = FastAPI()



class Transaction(BaseModel):
    transaction_id: str
    amount: float
    location: str
    payer_id: str
    payee_id: str
    timestamp: str
    device: str


def get_velocity(payer_id: str) -> int:
    now = time.time()
    key = f"txns:{payer_id}"

    r.zadd(key, {f"{now}": now})             
    r.zremrangebyscore(key, 0, now - WINDOW_SECONDS)   
    velocity = r.zcard(key)                   
    r.expire(key, WINDOW_SECONDS)             

    return velocity



@app.get("/")

def home():
    return {"message": "Welcome to the Scoring service API!"}


@app.post("/score")

def score_transaction(txn: Transaction):

    velocity = get_velocity(txn.payer_id)
    vel_score = min(velocity / 20.0 , 1.0)
    amt_score = min(txn.amount / 100000.0 , 1.0)
    score = round((vel_score + amt_score) / 2 , 3) 
    decision = "fraud" if score > 0.5 else "legit"

    return {
        "transaction_id": txn.transaction_id,
        "score": score,
        "decision": decision
    }

