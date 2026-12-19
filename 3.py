classDiagram
class Character {
    +name: str
    +move()
}
class Archer {
    +shoot()
}
class Knight {
    +attack_sword()
}
Character <|-- Archer
Character <|-- Knight
