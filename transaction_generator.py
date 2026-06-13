import random
import uuid
import time
from datetime import datetime

city = ['Delhi' , 'Mumbai' , 'Bangalore' , 'Chennai' , 'Kolkata' , 'Hyderabad' , 'Pune' , 'Ahmedabad' , 'Jaipur' , 'Lucknow']
user_ids = [f"user_{i}" for i in range(1 , 101)]
devices = [f"device_{i}" for i in range(1 , 101)]


def generate_transaction():
    transaction_id = str(uuid.uuid4())
    amount = round(random.uniform(10.0 , 100000.0) , 2)
    location = random.choice(city)
    payer_id = random.choice(user_ids)
    payee_id = random.choice(user_ids)

    while payee_id == payer_id:
        payee_id = random.choice(user_ids)

    timestamp = datetime.now().isoformat()
    device = random.choice(devices)

    if random.random() < 0.02:
        amount = round(random.uniform(50000.0 , 100000.0) , 2)
        is_fraud = True
    else:
        is_fraud = False
    transaction = {
        "transaction_id": transaction_id,
        "amount": amount,
        "location": location,
        "payer_id": payer_id,
        "payee_id": payee_id,
        "timestamp": timestamp,
        "device": device,
        "is_fraud": is_fraud
    }

    return transaction

def generate_mule_burst():
    mule_payee = random.choice(user_ids)
    burst = []

    num_payers = random.randint(20, 40)

    for _ in range(num_payers):
        payer = random.choice(user_ids)
        while payer == mule_payee:
            payer = random.choice(user_ids)

        txn = {
            "transaction_id": str(uuid.uuid4()),
            "amount": round(random.uniform(10.0, 1000.0), 2),
            "location": random.choice(city),
            "payer_id": payer,
            "payee_id": mule_payee,
            "timestamp": datetime.now().isoformat(),
            "device": random.choice(devices),
            "is_fraud": True,
        }
        burst.append(txn)

    return burst

def stream_transactions(rate_per_second):

    delay = 1.0 / rate_per_second

    while True:
        if random.random() < 0.01:
            burst = generate_mule_burst()
            for txn in burst:
                print(txn)
                time.sleep(delay)
        else:
            transaction = generate_transaction()
            print(transaction)
            time.sleep(delay)


if __name__ == "__main__":

    stream_transactions(rate_per_second=5)

