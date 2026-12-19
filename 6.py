classDiagram
class User {
    +nickname: str
}
class Post {
    +text: str
}
class Comment {
    +text: str
}
User *-- Post
Post *-- Comment
