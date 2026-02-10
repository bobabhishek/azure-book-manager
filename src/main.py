import os
from library import Library
from api_client import GoogleBooksClient


def main():
    # #PathSafe
    BASE_DIR = os.path.dirname(os.path.dirname(__file__))
    json_path = os.path.join(BASE_DIR, "data", "books.json")

    # #InitializeLibrary
    library = Library(json_path)

    # #InitializeAPI
    API_KEY = "AIzaSyAQDGGNJmSo2-pvuoxAjZOQLZtE5uNeGzk"
    api = GoogleBooksClient(API_KEY)

    print("=== Book Manager ===")

    # #UserInput
    query = input("Enter book topic to search (API): ").strip()
    limit_input = input("How many books to fetch? (default 5): ").strip()

    limit = int(limit_input) if limit_input.isdigit() else 5

    print("\nFetching books from API...\n")

    # #APIFetch
    books = api.search_books(query, limit)

    if not books:
        print("No books found from API.")
        return

    # #StoreBooks
    for book in books:
        library.add_book(book)
        print(f"Added: {book.title} by {book.author}")

    # #SearchLocal
    print("\nSearch in local library")
    keyword = input("Enter keyword to search locally: ").strip()

    results = library.search(keyword)

    if not results:
        print("No matching books found in library.")
    else:
        print("\nSearch Results:")
        for r in results:
            print("-", r.title, "by", r.author)


# #MainGuard
if __name__ == "__main__":
    main()
