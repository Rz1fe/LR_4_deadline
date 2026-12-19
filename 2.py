classDiagram
class CreditCard {
    -number: str
    -cvc: str
    +owner_name: str
    #balance: float
    +pay(amount)
    -check_pin(pin)
}
