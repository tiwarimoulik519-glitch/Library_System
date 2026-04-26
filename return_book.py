from utils import books, issued_books
import datetime

def calculate_fine(late_days):
    fine = 0
    base = 10
    for i in range(1, late_days + 1):
        week = (i - 1) // 7 + 1
        rate = base
        for j in range(1, week + 1):
            rate *= j
        fine += rate
    return fine

def return_book():
    book_name = input("Enter book name to return: ").upper()
    if book_name not in issued_books:
        print("❌ Error: This book was not issued.")
        return

    record = issued_books[book_name]
    today = datetime.date.today()
    used_days = (today - record["issue_date"]).days
    
    if used_days <= record["days"]:
        print("✅ Returned on time. No fine.")
    else:
        late = used_days - record["days"]
        fine = calculate_fine(late)
        print(f"⚠️ Late by {late} days. Total Fine: ₹{fine}")

    books[book_name]["available"] = True
    del issued_books[book_name]
    print("✅ Book records updated.")
    