class Invoice:
    def __init__(self, balance):
        self.balance = balance
        self.paid = balance == 0

    def apply_payment(self, amount):
        if self.paid:
            raise ValueError("Invoice already paid")

        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.balance:
            raise ValueError("Amount exceeds balance")

        self.balance -= amount

        if self.balance == 0:
            self.paid = True

        return self.balance
