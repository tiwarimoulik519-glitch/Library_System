from utils import books

def add():
    book_name = input("Enter book name to add: ").upper()
    if book_name in books:
        print(f"⚠️ Notice: '{book_name}' already exists in the system.")
    else:
        books[book_name] = {"available": True}
        print(f"✅ Success: '{book_name}' added to library.")