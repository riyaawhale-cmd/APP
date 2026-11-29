class UPI:
    def pay(self,amount):
        print("Paid Rs.",amount,"using Credit Card")

class CreditCard:
    def pay(self,amount):
        print("Paid Rs.",amount,"using Credit Card")

class PayPal:
    def pay(self,amount):
        print("Paid Rs.",amount,"using PayPal")

#Payment Processor
class PaymentProcessor:

    def __init__(self,strategy):
        self.strategy = strategy

    def process_payment(self,amount):
        self.strategy.pay(amount)

#Main Program

p1 = PaymentProcessor(UPI())
p1.process_payment(1000)

p2  = PaymentProcessor(CreditCard())
p2.process_payment(2000)

p3 = PaymentProcessor(PayPal())
p3.process_payment(3000)

