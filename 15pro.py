class CashPayment:
    def process_payment(self):
        print("Payment Processed through Cash")


class CardPayment:
    def process_payment(self):
        print("Payment Processed through Card")


class UPIPayment:
    def process_payment(self):
        print("Payment Processed through UPI")


cash = CashPayment()
card = CardPayment()
upi = UPIPayment()

payments = [cash, card, upi]

for p in payments:
    p.process_payment()