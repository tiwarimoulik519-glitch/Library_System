import datetime

# Dictionary managing book records with availability status
books = {
    "PYTHON": {"available": True},
    "DSA": {"available": True},
    "MACHINE LEARNING": {"available": True}
}

# Stores issued details: { "BOOK_NAME": {"student": name, "issue_date": date, "days": int} }
issued_books = {}