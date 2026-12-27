from collections import defaultdict
from collections.abc import Sequence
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

def analyze_transactions(transactions: Sequence[TransactionInput]) -> Sequence[TransactionGrouped]:
    unique_users = []
    result = []

    for tr in transactions:
        user_id, amount, status = tr.values()
        if status != STATUS_COMPLETED:
            continue

        is_append = False

        try:
            user_index = unique_users.index(user_id)
            transaction_result = result[user_index]            
            
        except ValueError:
            unique_users.append(user_id)            
            transaction_result = defaultdict(int)
            transaction_result["user_id"] = user_id
            is_append = True         

        transaction_result["total"] += amount
        transaction_result["count"] += 1
        transaction_result["average"] = transaction_result["total"] / transaction_result["count"]

        if is_append:
            result.append(dict(transaction_result))

    return result