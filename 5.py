classDiagram
class Order {
    +status: str
}
class Product {
    +title: str
    +price: float
}
class DeliveryPerson {
    +speed: float
}
class Courier {
    +call_client()
}
class Drone {
    +fly()
}
Order *-- Product
Order o-- DeliveryPerson
DeliveryPerson <|-- Courier
DeliveryPerson <|-- Drone
