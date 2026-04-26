from utils import books, issued_books
import datetime

def issue():
    book_name = input("Enter book name to issue: ").upper()

    if book_name not in books:
        print("❌ Error: Book not found.")
        return
    if not books[book_name]["available"]:
        print("❌ Error: Book is already issued.")
        return

    student = input("Enter student name: ")
    try:
        days = int(input("Enter number of days allowed: "))
    except ValueError:
        print("❌ Error: Please enter a valid number of days.")
        return

    issued_books[book_name] = {
        "student": student,
        "issue_date": datetime.date.today(),
        "days": days
    }
    books[book_name]["available"] = False

    print(f"\n✅ Issued to {student} on {datetime.date.today()}")
    print(f"⚠️ FINE NOTICE: After {days} days, fees apply (₹10/day, doubling weekly).")