# Book Manager

A small Python CLI tool to search books (via Google Books), save them locally, and export simple reports. Designed to be easy for non-technical users while providing straightforward extension points for developers.

## Features

- Search books using the Google Books API
- Persist selected books to a local JSON store (data/books.json)
- List and search your local collection
- Export basic CSV reports
- Simple, scriptable CLI entry point

## Requirements

- Python 3.8+
- requests

## Installation (Windows)

1. Clone or open the project folder in your IDE.
2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```

## Configuration

The Google Books API key can be provided via an environment variable. The code looks for BOOKS_API_KEY.

- Command Prompt (current session):
  ```
  set BOOKS_API_KEY=your_api_key_here
  ```
- PowerShell (current session):
  ```
  $env:BOOKS_API_KEY = "your_api_key_here"
  ```
- To persist the variable (Windows):
  ```
  setx BOOKS_API_KEY "your_api_key_here"
  ```

If no API key is provided the app may still work for unauthenticated requests but could be rate-limited.

## Usage

Run the main script from the project root:

```powershell
python src\main.py
```

Typical flows:

- Search for books by title/author (the CLI will prompt for query terms).
- Choose books to add to the local library.
- List saved books or run a local search.
- Export saved books to CSV using the provided utilities.

(See src/main.py for exact prompts and options.)

## Project layout

- src/main.py — CLI entry point
- src/api_client.py — GoogleBooksClient for API calls
- src/library.py — Library persistence and local search (data/books.json)
- src/book.py — Book model and serialization helpers
- src/csv_report.py — CSV export utilities
- data/books.json — persisted library (created/updated at runtime)
- data/classroom.csv — example CSV

## Development

- Open the project in VS Code or PyCharm.
- Run the CLI locally to exercise behavior.
- Add unit tests alongside modules (use pytest if added).

## Contributing

- Keep changes small. Open issues or PRs.
- Update README and tests for behavioral changes.


