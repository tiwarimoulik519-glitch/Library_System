from add_books import add
from issue_book import issue
from show_books import show
from return_book import return_book

def library():
    while True:
        print("\n" + "="*30)
        print("  LIBRARY MANAGEMENT SYSTEM")
        print("="*30)
        print("1. Add Book\n2. Show Books\n3. Issue Book\n4. Return Book\n5. Exit")
        
        choice = input("Enter choice: ")
        if choice == '1': add()
        elif choice == '2': show()
        elif choice == '3': issue()
        elif choice == '4': return_book()
        elif choice == '5': 
            print("Goodbye!"); break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    library()
    
    