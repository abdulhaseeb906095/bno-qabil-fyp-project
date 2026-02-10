import os

# (Path Fixer)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOKS_FILE = os.path.join(BASE_DIR, "books.txt")
STUDENTS_FILE = os.path.join(BASE_DIR, "students.txt")
ISSUED_FILE = os.path.join(BASE_DIR, "issued.txt")
#  Helper Functions -
def check_files():
    """Checks, Creates Files."""
    for file in [BOOKS_FILE, STUDENTS_FILE, ISSUED_FILE]:
        if not os.path.exists(file):
            open(file, 'w').close()

def save_to_file(filename, data):
    """Appends new data."""
    with open(filename, "a") as f:
        f.write(data + "\n")

def read_file(filename):
    """Reads, Returns List.."""
    if not os.path.exists(filename): return []
    with open(filename, "r") as f:
        return [line.strip() for line in f.readlines()]

def write_all(filename, lines):
    """Overwrites file data."""
    with open(filename, "w") as f:
        for line in lines:
            f.write(line + "\n")

# --- Book Management Functions (Same as before) ---
def add_book():
    """ADD NEW BOOK."""
    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()
    entry = f"{title} | {author}"
    save_to_file(BOOKS_FILE, entry)
    print(f" Success! Book '{title}' by {author} has been added to the library.")

def view_all_books():
    """Displays All Books"""
    books = read_file(BOOKS_FILE)
    if not books:
        print("\n No Books Registered.")
        return

    print("\n--- ALl Books in Library ---")
    print(f"{'Title':<30} | {'Author':<20}")
    print("-" * 55)
    for book in books:
        if book:
            parts = book.split('|')
            if len(parts) >= 2:
                title = parts[0].strip()
                author = parts[1].strip()
                print(f"{title:<30} | {author:<20}")

def search_book():
    """Search Book Records"""
    keyword = input("Search Book (Name/Author keyword): ").lower()
    books = read_file(BOOKS_FILE)
    found = False
    print("\n--- Search Results ---")
    for book in books:
        if keyword in book.lower():
            print(f"Found: {book}")
            found = True
    if not found:
        print(f" No book found matching '{keyword}'.")

def remove_book():
    """Permanently Remove Book"""
    title_to_remove = input("Enter exact Book Title to remove: ").strip().lower()
    books = read_file(BOOKS_FILE)
    new_books = []
    removed = False
    
    for book in books:
        if not book: continue
        parts = book.split('|')
        current_title = parts[0].strip().lower()
        
        if current_title == title_to_remove:
            removed = True
        else:
            new_books.append(book)
    
    if removed:
        write_all(BOOKS_FILE, new_books)
        print(f" Book '{title_to_remove.title()}' has been successfully removed.")
    else:
        print(f" Book named '{title_to_remove.title()}' was not found.")

# --- Student Management Functions ---
def add_student():
    """To enter a new student into the library system."""
    print("Roll No format example: 25f-ise-10")
    roll_no = input("Enter Roll No: ").strip()
    name = input("Enter Student Name: ").strip()
    dept = input("Enter Department (e.g., ISE): ").strip()
    year = input("Enter Year (e.g., 2025): ").strip()
    status = "OUT" # Default status
    
    entry = f"{roll_no} | {name} | {dept} | {year} | {status}"
    save_to_file(STUDENTS_FILE, entry)
    print(f" Success! Student '{name}' ({roll_no}) entry completed.")

def view_students():
    """View Students Status."""
    students = read_file(STUDENTS_FILE)
    print("\n-tudent List -")
    print(f"{'Roll No':<15} | {'Name':<20} | {'Dept':<10} | {'Status':<8}")
    print("-" * 60)
    for student in students:
        if student:
            parts = student.split('|')
            if len(parts) >= 5:
                print(f"{parts[0].strip():<15} | {parts[1].strip():<20} | {parts[2].strip():<10} | {parts[4].strip():<8}")
            elif len(parts) >= 3:
                print(f"{parts[0].strip():<15} | {parts[1].strip():<20} | {parts[2].strip():<10} | {'N/A':<8}")

def student_status():
    """Student  IN/OUT status ."""
    roll_no_to_find = input("Enter Student Roll No to change status (e.g., 25F-ISE-001): ").strip().upper()
    students = read_file(STUDENTS_FILE)
    new_students = []
    found = False
    
    for student in students:
        if not student:
            new_students.append(student)
            continue
            
        parts = [p.strip() for p in student.split('|')]
        current_roll_no = parts[0].upper()
        
        if current_roll_no == roll_no_to_find:
            found = True
            current_status = parts[4] if len(parts) > 4 else "OUT"
            new_status = "IN" if current_status == "OUT" else "OUT"
            
            parts[4] = new_status
            new_entry = " | ".join(parts)
            new_students.append(new_entry)
            print(f" Success! Status changed for {parts[1]} ({current_roll_no}). New status: **{new_status}**")
        else:
            new_students.append(student)

    if found:
        write_all(STUDENTS_FILE, new_students)
    else:
        print(f" Error: Roll No '{roll_no_to_find}' was not found.")

# --- Issue/Record Functions (Options shifted) ---
def issue_book():
    """Student ko book issue karne ka record darj karne ke liye."""
    roll_no = input("Enter Student Roll No: ").strip()
    book_title = input("Enter Book Title to Issue: ").strip()
    
    books = read_file(BOOKS_FILE)
    students = read_file(STUDENTS_FILE)
    
    book_exists = any(book_title.lower() in b.lower().split('|')[0] for b in books)
    student_exists = any(roll_no.lower() == s.split('|')[0].strip().lower() for s in students)
    
    if book_exists and student_exists:
        entry = f"{book_title} | {roll_no}"
        save_to_file(ISSUED_FILE, entry)
        print(f" Record Added: Book '{book_title}' issued to Roll No: {roll_no}.")
    else:
        print(" Error: BTitle or Roll Number not found in system.")

def view_issued_books():
    """Issuance ke saare records dekhne ke liye."""
    issued = read_file(ISSUED_FILE)
    print("\n-IIII ssued Books Records -")
    for item in issued:
        print(item)

# --- Main Menu ---
def main():
    check_files()
    while True:
        print("\n=== ibrary Management System (Python) ===")
        print("--- Book Management ---")
        print("1.  Add New Book")
        print("2.  View All Books")
        print("3.  Remove Book")
        print("4.  Search Book by Name/Author")
        print("--- Student Management ---")
        print("5.  Add New Student Entry")
        print("6.  View All Students & Status")
        print("7.  ** STUDENT IN/OUT STATUS**")  
        print("--- Records & Exit ---")
        print("8.  Issue Book Record")
        print("9.  View All Issued Records")
        print("10. Exit")
        
        choice = input("Enter your choice (1-10): ")
        
        if choice == '1': add_book()
        elif choice == '2': view_all_books()
        elif choice == '3': remove_book()
        elif choice == '4': search_book()
        elif choice == '5': add_student()
        elif choice == '6': view_students()
        elif choice == '7': student_status() 
        elif choice == '8': issue_book()
        elif choice == '9': view_issued_books()
        elif choice == '10': 
            print("System is shutting down. Shukriya!")
            break
        else:
            print("Invalid selection. Please choose a number from 1 to 10.")

if __name__ == "__main__":
    main()
