from collections.abc import Iterable
from typing import TypedDict

STATUS_COMPLETED = "completed"

class TransactionInput(TypedDict):
    user_id: int
    amount: int
    status: str

class TransactionGrouped(TypedDict):
    user_id: int
    total: int
    count: int
    average: float

def analyze_transactions(transactions: Iterable[TransactionInput]) -> Iterable[TransactionGrouped]:
    result = []
    users = {}

    for tr in transactions:
        user_id = tr["user_id"]
        amount = tr["amount"]
        status = tr["status"]
        if status != STATUS_COMPLETED:
            continue

        if users.get(user_id):
            users[user_id]["total"] += amount
            users[user_id]["count"] +=1
        else:
            users[user_id] = { "total": amount, "count": 1 }
    result = [{ "user_id": user_id, "total": users[user_id]["total"], "count": users[user_id]["count"] } for user_id in users.keys()]
    
    result_averaged = map(lambda r: r | {"average": r["total"] / r["count"]}, result)
    return sorted(
        list(result_averaged),
        key=lambda row: (-row["total"], row["user_id"])
    )