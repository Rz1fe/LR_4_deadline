classDiagram
class SmartLight {
    +brightness: int
    +color: str
    -is_on: bool
    +turn_on()
    +turn_off()
    +set_color(new_color)
}
