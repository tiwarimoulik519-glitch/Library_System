from utils import books

def show():
    print("\n--- Current Library Inventory ---")
    if not books:
        print("Library is empty.")
        return
    for name, data in books.items():
        status = "Available" if data["available"] else "Issued"
        print(f"📖 {name:15} | Status: {status}")
        