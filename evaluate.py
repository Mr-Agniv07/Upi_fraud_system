import requests
import transaction_generator as gen

SCORE_URL = "http://localhost:8000/score"

session = requests.Session()


def build_batch(n_normal=1000, n_bursts=5):
    """A labeled batch: mostly normal txns + a few mule bursts."""
    batch = [gen.generate_transaction() for _ in range(n_normal)]
    for _ in range(n_bursts):
        batch.extend(gen.generate_mule_burst())   
    return batch


def score_one(txn: dict) -> dict:
    """POST one transaction to the live /score endpoint, return its verdict."""
    resp = session.post(SCORE_URL, json=txn)
    resp.raise_for_status()
    return resp.json()


def evaluate(batch):
    TP = FP = FN = TN = 0

    for txn in batch:
        truth = txn["is_fraud"]                         
        predicted_fraud = score_one(txn)["decision"] == "fraud"

        TP += 1 if (truth == True and predicted_fraud == True) else 0 
        FP += 1 if (truth == False and predicted_fraud == True) else 0
        FN += 1 if (truth == True and predicted_fraud == False) else 0
        TN += 1 if (truth == False and predicted_fraud == False) else 0

    precision = TP / (TP + FP)
    recall = TP / (TP + FN)

    print(f"Confusion matrix:  TP={TP}  FP={FP}  FN={FN}  TN={TN}")
    print(f"Precision: {precision:.3f}  Recall: {recall:.3f}")


if __name__ == "__main__":
    batch = build_batch()
    print(f"Scoring {len(batch)} transactions against {SCORE_URL} ...")
    evaluate(batch)