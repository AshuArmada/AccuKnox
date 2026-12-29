# Python data exercises

Install the dependencies with:

```powershell
python -m pip install -r requirements.txt
```

Run these commands from the project directory:

- `python import_user.py` reads `user.csv`, saves users in `users.db`, and prints the rows. Email addresses identify duplicates; existing rows are skipped rather than updated.
- `python fetch_books.py` fetches Python-related books from Open Library, saves them in `books.db`, and prints the rows. Books with the same title, first author, and publication year are treated as duplicates. Existing duplicate rows are not removed.
- `python student_score_visual.py` fetches sample users from DummyJSON, prints an average, and displays a bar chart. Close the chart window to finish the script.

Assumptions: The score exercise uses DummyJSON users' body weights as sample numeric scores because that API does not provide test scores. The resulting average and chart do not represent real student test scores. Book authors are limited to the first author returned by the API; missing titles or authors are shown as `Unknown`.

The API scripts require an internet connection. SQLite is included with Python and does not need a separate pip installation. Database files are created in the current directory.
