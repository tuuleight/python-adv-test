import unittest

from analyze_transactions import analyze_transactions


class AnalyzeTest(unittest.TestCase):
    def test_ignores_transactions_that_are_not_completed(self):
            transactions = [
                {"user_id": 1, "amount": 100, "status": "pending"},
                {"user_id": 2, "amount": 50, "status": "failed"},
            ]
    
            self.assertEqual(analyze_transactions(transactions), [])
    
    def test_empty_transactions(self):
        self.assertEqual(analyze_transactions([]), [])

    def test_single_completed_transaction(self):
        transactions = (
            {"user_id": 1, "amount": 100, "status": "completed"}
            for _ in range(1)
        )

        self.assertEqual(
            analyze_transactions(transactions),
            [{"user_id": 1, "total": 100, "count": 1, "average": 100}],
        )

    
    def test_aggregates_completed_transactions_per_user(self):
        transactions = [
            {"user_id": 1, "amount": 100, "status": "completed"},
            {"user_id": 2, "amount": 50, "status": "completed"},
            {"user_id": 1, "amount": 200, "status": "completed"},
        ]

        self.assertEqual(
            analyze_transactions(transactions),
            [
                {"user_id": 1, "total": 300, "count": 2, "average": 150},
                {"user_id": 2, "total": 50, "count": 1, "average": 50},
            ],
        )

    def test_provided_data(self):
        transactions = [
            {"user_id": 1, "amount": 100, "status": "completed"},
            {"user_id": 2, "amount": 50, "status": "completed"},
            {"user_id": 1, "amount": 200, "status": "pending"},
            {"user_id": 3, "amount": 80, "status": "failed"},
            {"user_id": 1, "amount": 150, "status": "completed"},
            {"user_id": 2, "amount": 70, "status": "completed"},
            {"user_id": 4, "amount": 0, "status": "completed"},
        ]

        self.assertEqual(
            analyze_transactions(transactions),
            [
                {
                    "user_id": 1,
                    "total": 250,
                    "count": 2,
                    "average": 125.0,
                },
                {
                    "user_id": 2,
                    "total": 120,
                    "count": 2,
                    "average": 60.0,
                },
                {
                    "user_id": 4,
                    "total": 0,
                    "count": 1,
                    "average": 0.0,
                },
            ],
        )

    def test_sorts_by_total_descending(self):
        transactions = [
            {"user_id": 1, "amount": 10, "status": "completed"},
            {"user_id": 2, "amount": 100, "status": "completed"},
        ]
    
        result = analyze_transactions(transactions)
    
        self.assertEqual(
            [row["user_id"] for row in result],
            [2, 1],
        )

if __name__ == "__main__":
    unittest.main()
