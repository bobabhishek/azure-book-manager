# #APIFetch
# #RequestsLibrary
# #GoogleBooksAPI

import requests
from book import Book


class GoogleBooksClient:
    BASE_URL = "https://www.googleapis.com/books/v1/volumes"

    def __init__(self, api_key):
        self.api_key = api_key

    # #FetchBooks
    # #ExternalAPIIntegration
    def search_books(self, query, limit=5):
        params = {
            "q": query,
            "maxResults": limit,
            "key": self.api_key
        }

        response = requests.get(
            self.BASE_URL,
            params=params,
            timeout=10  # #NetworkSafety
        )
        response.raise_for_status()  # #FailFast

        data = response.json()
        books = []

        for item in data.get("items", []):
            volume = item.get("volumeInfo", {})

            title = volume.get("title")
            authors = volume.get("authors", [])
            author = ", ".join(authors)

            year = volume.get("publishedDate", "")[:4]
            publisher = volume.get("publisher")
            description = volume.get("description")
            thumbnail = volume.get("imageLinks", {}).get("thumbnail")

            isbn_list = volume.get("industryIdentifiers", [])
            isbn = isbn_list[0]["identifier"] if isbn_list else None

            if title and author:
                books.append(
                    Book(
                        title=title,
                        author=author,
                        year=year,
                        isbn=isbn,
                        publisher=publisher,
                        description=description,
                        thumbnail=thumbnail
                    )
                )

        return books
