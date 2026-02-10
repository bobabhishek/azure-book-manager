# #BookClass
# #OOPDesign
# #DataModel

class Book:
    def __init__(
        self,
        title,
        author,
        year=None,
        isbn=None,
        publisher=None,
        description=None,
        thumbnail=None
    ):
        self.title = title
        self.author = author
        self.year = year
        self.isbn = isbn
        self.publisher = publisher
        self.description = description
        self.thumbnail = thumbnail

    # #JSONSerialization
    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "isbn": self.isbn,
            "publisher": self.publisher,
            "description": self.description,
            "thumbnail": self.thumbnail
        }

    # #JSONDeserialization
    @staticmethod
    def from_dict(data):
        return Book(
            title=data["title"],
            author=data["author"],
            year=data.get("year"),
            isbn=data.get("isbn"),
            publisher=data.get("publisher"),
            description=data.get("description"),
            thumbnail=data.get("thumbnail")
        )
