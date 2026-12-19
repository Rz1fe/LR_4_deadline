classDiagram
class Playlist {
    +name: str
    +songs: list
}
class Song {
    +title: str
    +duration: float
}
Playlist o-- Song
