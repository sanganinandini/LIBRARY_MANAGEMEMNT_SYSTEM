import datetime

books = []
borrowers = []
logs = []

def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    books.append({'title': title, 'author': author, 'available': True})
    print(f"Book '{title}' added successfully.")

def issue_book():
    borrower = input("Enter borrower name: ")
    title = input("Enter book title to issue: ")
    for book in books:
        if book['title'] == title and book['available']:
            book['available'] = False
            date_issued = datetime.date.today()
            borrowers.append({'name': borrower, 'title': title, 'date_issued': date_issued})
            logs.append(f"{borrower} borrowed '{title}' on {date_issued}")
            print("Book issued successfully.")
            return
    print("Book not available or doesn't exist.")

def return_book():
    borrower = input("Enter borrower name: ")
    title = input("Enter book title to return: ")
    for record in borrowers:
        if record['name'] == borrower and record['title'] == title:
            date_returned = datetime.date.today()
            delta = (date_returned - record['date_issued']).days
            fine = 0
            if delta > 14:
                fine = (delta - 14) * 2
            borrowers.remove(record)
            for book in books:
                if book['title'] == title:
                    book['available'] = True
            logs.append(f"{borrower} returned '{title}' on {date_returned} (Fine: ₹{fine})")
            print(f"Book returned. Fine: ₹{fine}")
            return
    print("Record not found.")

def view_books():
    print("\nAvailable Books:")
    for book in books:
        status = "Available" if book['available'] else "Issued"
        print(f"- {book['title']} by {book['author']} [{status}]")

def most_borrowed():
    from collections import Counter
    titles = [record['title'] for record in borrowers]
    counter = Counter(titles)
    print("\nMost Borrowed Books:")
    for title, count in counter.most_common(5):
        print(f"- {title}: {count} times")

def export_logs():
    with open("library_logs.txt", "w") as f:
        for entry in logs:
            f.write(entry + "\n")
    print("Logs exported to 'library_logs.txt'.")

def menu():
    while True:
        print("\nLibrary Management System")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View Books")
        print("5. View Most Borrowed")
        print("6. Export Logs")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_book()
        elif choice == '2':
            issue_book()
        elif choice == '3':
            return_book()
        elif choice == '4':
            view_books()
        elif choice == '5':
            most_borrowed()
        elif choice == '6':
            export_logs()
        elif choice == '7':
            break
        else:
            print("Invalid choice. Try again.")

menu()

