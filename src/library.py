import json
from book import Book


class Library:
    def __init__(self, json_path):
        self.json_path = json_path
        self.books = self.load_books()

    # #LoadData
    # #PersistentState
    def load_books(self):
        try:
            with open(self.json_path, "r") as f:
                content = f.read().strip()
                if not content:
                    return []
                data = json.loads(content)
                return [Book.from_dict(b) for b in data]
        except FileNotFoundError:
            return []

    # #SaveData
    # #JSONStorage
    def save_books(self):
        with open(self.json_path, "w") as f:
            json.dump([b.to_dict() for b in self.books], f, indent=4)

    # #AddBook
    def add_book(self, book: Book):
        self.books.append(book)
        self.save_books()

    # #SearchFeature
    def search(self, keyword):
        return [
            b for b in self.books
            if keyword.lower() in b.title.lower()
        ]
