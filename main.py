# Names: Al Kaleshi, Daniel Kim, Josh Thomas
# Group: 7
# Professor: Glavic
# Course: CS480
# Database Project - Library Management Application
# Project Description:
# This is a library management application where there are two main roles: Librarians and Clients.
# Librarians can register/manage clients, register/delete documents from the library, and see which
# books are lent out. Clients can search for documents, borrow documents, and return documents.

import psycopg2
import objecttier

#######################################
### MENUS #############################
#######################################

# Librarian-related Menus
def librarian_menu(dbConn, email): # librarian homepage
    while True:
        print()
        print("Librarian Menu:")
        print("1. Document Management")
        print("2. Client Management")
        print("3. Logout")
        librarian_choice = input("Choose an option: ")

        if librarian_choice == '1': # document management
            librarian_document_management_menu(dbConn)
        elif librarian_choice == '2': # client management
            librarian_client_management_menu(dbConn)
        elif librarian_choice == '3': # logout
            print()
            print("Logging out...")
            break
        else: # invalid choice
            print("Invalid option. Please try again.")

def librarian_document_management_menu(dbConn): # librarian document management
    while True:
        print()
        print("Document Management:")
        print("1. View Documents")
        print("2. Add Document")
        print("3. Update Document")
        print("4. Add/Remove Document Copies")
        print("5. Back")
        lib_doc_choice = input("Choose an option: ")

        if lib_doc_choice == '1': # view documents
            view_documents(dbConn)
        elif lib_doc_choice == '2': # add document
            add_document(dbConn)
        elif lib_doc_choice == '3': # update document
            update_document(dbConn)
        elif lib_doc_choice == '4': # add/delete document copies
            add_delete_copies(dbConn)
        elif lib_doc_choice == '5': # back
            break
        else: # invalid choice
            print("Invalid option. Please try again.")

def librarian_client_management_menu(dbConn): # librarian client management
    while True:
        print()
        print("Client Management:")
        print("1. View Clients")
        print("2. Register Client")
        print("3. Update Client")
        print("4. Delete Client")
        print("5. Back")
        lib_client_choice = input("Choose an option: ")

        if lib_client_choice == '1': # view clients
            view_clients(dbConn)
        elif lib_client_choice == '2': # register client
            register_client(dbConn)
        elif lib_client_choice == '3': # update client
            update_client(dbConn)
        elif lib_client_choice == '4': # delete client
            delete_client(dbConn)
        elif lib_client_choice == '5': # back
            break
        else: # invalid choice
            print("Invalid option. Please try again.")

# Client-related Menus
def client_menu(dbConn, email): # client homepage
    while True:
        print()
        print("Client Menu:")
        print("1. Manage Documents")
        print("2. Manage Account")
        print("3. Logout")
        client_choice = input("Choose an option: ")
                        
        if client_choice == '1': # manage documents
            client_manage_documents_menu(dbConn, email)
        elif client_choice == '2': # manage account
            client_manage_account_menu(dbConn, email)
        elif client_choice == '3': # logout
            print()
            print("Logging out...")
            break
        else: # invalid choice
            print("Invalid option. Please try again.")

def client_manage_documents_menu(dbConn, email): # client document management
    while True:
        print()
        print("Manage Documents:")
        print("1. Search Documents")
        print("2. Borrow Document (ID)")
        print("3. Return Document (ID)")
        print("4. View Borrowed Documents")
        print("5. Back")
        client_doc_choice = input("Choose an option: ")
                                
        if client_doc_choice == '1': # search documents
            search_documents(dbConn)
        elif client_doc_choice == '2': # borrow a document
            borrow_document(dbConn, email)
        elif client_doc_choice == '3': # return a document
            return_document(dbConn, email)
        elif client_doc_choice == '4': # view borrowed documents
            view_borrowed_documents(dbConn, email)
        elif client_doc_choice == '5': # back
            break
        else: # invalid choice
            print("Invalid option. Please try again.")

def client_manage_account_menu(dbConn, email): # client account management
    while True:
        print()
        print("Manage Account:")
        print("1. View Overdue Fees")
        print("2. Pay Overdue Fees")
        print("3. Manage Payment Methods")
        print("4. Back")
        client_account_choice = input("Choose an option: ")
                                
        if client_account_choice == '1': # view overdue fees
            view_overdue_fees(dbConn, email)
        elif client_account_choice == '2': # pay overdue fees
            pay_overdue_fees(dbConn, email)
        elif client_account_choice == '3': # manage payment methods
            client_manage_payment_menu(dbConn, email)
        elif client_account_choice == '4': # back
            break
        else: # invalid choice
            print("Invalid option. Please try again.")

def client_manage_payment_menu(dbConn, email): # client payment method management
    while True:
        print()
        print("Manage Payment Methods:")
        print("1. View Payment Methods:")
        print("2. Add Payment Method")
        print("3. Update Payment Method")
        print("4. Remove Payment Method")
        print("5. Back")
        payment_choice = input("Choose an option: ")

        if payment_choice == '1': # view payment methods
            pass # not implemented yet                        
        elif payment_choice == '2': # add payment method
            add_payment_method(dbConn, email)
        elif payment_choice == '3': # update payment method
            update_payment_method(dbConn, email)
        elif payment_choice == '4': # remove payment method
            remove_payment_method(dbConn, email)
        elif payment_choice == '5': # back
            break
        else: # invalid choice
            print("Invalid option. Please try again.")

#######################################
#######################################
#######################################

#######################################
### INPUT/AUTHENTICATION ##############
#######################################

# non_empty_input():
# Function to get non-empty input from user.
def non_empty_input(prompt, field_name):
    value = input(prompt)
    while value.strip() == "":
        print(f"{field_name} cannot be empty. Please enter a valid {field_name.lower()}.")
        value = input(prompt)
    return value

# authenticate_user():
# Function to authenticate the user's credentials (only let in if valid email and password)
def authenticate_user(dbConn, role):
    email = input("\nEmail: ")
    while not email:
        email = input("Email: ")

    password = input("Password: ")
    while not password:
        password = input("Password: ")

    if objecttier.valid_login(dbConn, email, password, role): # valid email/password
        return True, email
    else: # invalid email/password
        return False, email

#######################################
#######################################
#######################################

#######################################
### ACTION FUNCTIONS ##################
#######################################

# Librarian actions

# view_documents():
# Shows the documents in the catalog
def view_documents(dbConn):
    print()
    print("Documents in the Library:")
    documents = objecttier.get_documents(dbConn)
    for document in documents:
        print(document.toString())
        print()

# get_authors_names():
# Retrieves author name inputs when adding or updating documents
def get_authors_names():
    authors = []
    while True:
        print("Enter author details:")
        first_name = non_empty_input("Enter first name: ", "First name")
        middle_name = input("Enter middle name (optional): ")
        last_name = non_empty_input("Enter last name: ", "Last name")
        authors.append([first_name.strip(), middle_name.strip(), last_name.strip()])

        add_another_author = False
        while True:
            continue_adding = input("Add another author? (y/n): ")
            if continue_adding.lower() == 'y':
                add_another_author = True
                break
            elif continue_adding.lower() == 'n':
                add_another_author = False
                break
            else:
                print("Invalid input.")
        
        if add_another_author is False:
            break

    return authors

# add_document():
# Adds a document to the library catalog
def add_document(dbConn):
    print()
    doc_type = input("Enter document type (1. Book, 2. Journal Article, 3. Magazine): ")

    if doc_type == '1': # book
        print()
        print("Enter details for new book:")
        fmt = non_empty_input("Enter format (1. Physical, 2. Electronic): ", "Format")
        fmt = 'physical' if fmt == '1' else 'electronic'
        title = non_empty_input("Enter book title: ", "Title")
        authors = get_authors_names()
        edition = non_empty_input("Enter edition: ", "Edition")
        publisher = non_empty_input("Enter publisher: ", "Publisher")
        year = non_empty_input("Enter year of publication: ", "Year")
        isbn = non_empty_input("Enter ISBN: ", "ISBN")
        pages = non_empty_input("Enter number of pages: ", "Pages")
        total_copies = non_empty_input("Enter total copies: ", "Total copies")

        book_info = [fmt, publisher, total_copies, title, edition, year, pages, isbn, authors]
        print(f"Adding the following book to the database: {book_info}")
        objecttier.add_book(dbConn, book_info)

    elif doc_type == '2': # journal article
        print()
        print("Enter details for the new journal article:")
        fmt = non_empty_input("Enter format (1. Physical, 2. Electronic): ", "Format")
        fmt = 'physical' if fmt == '1' else 'electronic'
        title = non_empty_input("Enter article title: ", "Title")
        authors = get_authors_names()
        journal_name = non_empty_input("Enter journal name: ", "Journal name")
        issue = non_empty_input("Enter issue: ", "Issue")
        issue_number = non_empty_input("Enter issue number: ", "Issue number")
        year = non_empty_input("Enter year of publication: ", "Year")
        publisher = non_empty_input("Enter publisher: ", "Publisher")
        total_copies = non_empty_input("Enter total copies: ", "Total copies")
        
        ja_info = [fmt, title, journal_name, issue, issue_number, year, publisher, total_copies, authors]
        print(f"Adding the following journal article to the database: {ja_info}")
        objecttier.add_journal_article(dbConn, ja_info)

    elif doc_type == '3': # magazine
        print()
        print("Enter details for the new magazine:")
        fmt = non_empty_input("Enter format (1. Physical, 2. Electronic): ", "Format")
        fmt = 'physical' if fmt == '1' else 'electronic'
        name = non_empty_input("Enter magazine name: ", "Name")
        month = non_empty_input("Enter month of issue (e.g., January): ", "Month")
        year = non_empty_input("Enter year of publication: ", "Year")
        isbn = non_empty_input("Enter ISBN: ", "ISBN")
        publisher = non_empty_input("Enter publisher: ", "Publisher")
        total_copies = non_empty_input("Enter total copies: ", "Total copies")
        
        mag_info = [fmt, publisher, total_copies, name, month, year, isbn]
        print(f"Adding the following magazine to the database: {mag_info}")
        objecttier.add_magazine(dbConn, mag_info)

    else: # invalid input
        print("Invalid option, cancelling...")

# update_document():
# Updates the information of a document
def update_document(dbConn):
    print()
    doc_id = input("Enter document ID of document to update: ")
    doc_fmt = input("Enter document format of document to update (1. Physical, 2. Electronic): ")
    doc_fmt = 'physical' if doc_fmt == '1' else 'electronic'
    if objecttier.exists_document(dbConn, doc_id, doc_fmt) is False:
        print("No document of this id and type exists in the catalog, cancelling...")
        return
    
    doc_type = objecttier.get_document_type(dbConn, doc_id, doc_fmt)

    if doc_type == 'book':
        update_book_details(dbConn, doc_id, doc_fmt)
    elif doc_type == 'journal_article':
        update_journal_article_details(dbConn, doc_id, doc_fmt)
    elif doc_type == 'magazine':
        update_magazine_details(dbConn, doc_id, doc_fmt)

# update_book_details():
# Updates the information of a book
def update_book_details(dbConn, doc_id, doc_fmt):
    print()
    print("Enter new details for the book (leave blank to keep current value):")
    title = input("Enter new book title: ") or None
    authors = get_authors_names()
    edition = input("Enter new edition: ") or None
    publisher = input("Enter new publisher: ") or None
    year = input("Enter new year of publication: ") or None
    isbn = input("Enter new ISBN: ") or None
    pages = input("Enter new number of pages: ") or None

    book_updates = (publisher, title, edition, year, pages, isbn, authors)
    print(f"Updated: {title}")
    objecttier.update_book(dbConn, doc_id, doc_fmt, book_updates)

# update_journal_article_details():
# Updates the information of a journal article
def update_journal_article_details(dbConn, doc_id, doc_fmt):
    print()
    print("Enter new details for the journal article (leave blank to keep current value):")
    title = input("Enter new article title: ") or None
    authors = get_authors_names()
    journal_name = input("Enter new journal name: ") or None
    issue = input("Enter new issue: ") or None
    issue_number = input("Enter new issue number: ") or None
    year = input("Enter new year of publication: ") or None
    publisher = input("Enter new publisher: ") or None

    ja_updates = (publisher, title, journal_name, issue, issue_number, year, authors)
    print(f"Updated: {title}")
    objecttier.update_journal_article(dbConn, doc_id, doc_fmt, ja_updates)

# update_magazine_details():
# Updates the information of a magazine
def update_magazine_details(dbConn, doc_id, doc_fmt):
    print()
    print("Enter new details for the magazine (leave blank to keep current value):")
    name = input("Enter new magazine name: ") or None
    publisher = input("Enter new publisher: ") or None
    month = input("Enter new month of issue: ") or None
    year = input("Enter new year of publication: ") or None
    isbn = input("Enter new ISBN: ") or None

    magazine_updates = (publisher, name, month, year, isbn)
    print(f"Updated: {name}")
    objecttier.update_magazine(dbConn, doc_id, doc_fmt, magazine_updates)

# add_delete_copies(dbConn):
# adds or removes copies of a document from the catalog
def add_delete_copies(dbConn):
    print()
    choice = input("Enter choice (1. Add, 2. Remove): ")
    if choice == '1': # add copies
        print()
        doc_id = input("Enter document ID to add copies for: ")
        fmt = input("Enter format of the document (1. Physical, 2. Electronic): ")
        fmt = 'physical' if fmt == '1' else 'electronic'
        add_copies = input("Enter additional number of copies: ")
        objecttier.add_copies(dbConn, doc_id, fmt, int(add_copies))
    elif choice == '2': # remove copies
        print()
        doc_id = input("Enter document ID to delete copies for: ")
        fmt = input("Enter format (1. physical, 2. electronic): ")
        fmt = 'physical' if fmt == '1' else 'electronic'
        sub_copies = input("Enter removal number of copies: ")
        objecttier.delete_copies(dbConn, doc_id, fmt, int(sub_copies))
    else: # invalid input
        print("Invalid option, cancelling...")

# view_clients():
# Shows the list of clients registered in the system
def view_clients(dbConn):
    print()
    print("Clients registered in the system:")
    clients = objecttier.get_clients(dbConn)
    for client in clients:
        print(client.toString())
        print()

# get_addresses():
# Collects addresses until user decides to stop. Requires at least one address.
def get_addresses():
    print()
    print("Enter at least one address:")
    addresses = []
    while True:
        street_number = non_empty_input("Enter street number: ", "Street number")
        street_name = non_empty_input("Enter street name: ", "Street name")
        city = non_empty_input("Enter city: ", "City")
        state = non_empty_input("Enter state: ", "State")
        zip_code = non_empty_input("Enter zip code: ", "Zip code")
        addresses.append([street_number, street_name, city, state, zip_code])

        add_another_address = False
        while True:
            continue_adding = input("Add another address? (y/n): ")
            if continue_adding.lower() == 'y':
                add_another_address = True
                break
            elif continue_adding.lower() == 'n':
                add_another_address = False
                break
            else:
                print("Invalid input.")
        
        if add_another_address is False:
            break

    return addresses

# get_payment_methods():
# Collects payment methods; optional, user can choose to add or skip
def get_payment_methods():
    add_payment = input("Would you like to add a payment method? (y/n): ")
    payment_methods = []

    if add_payment.lower() == 'y':
        while True:
            card_number = non_empty_input("Enter card number: ", "Card number")
            street_number = non_empty_input("Enter billing street number: ", "Street number")
            street_name = non_empty_input("Enter billing street name: ", "Street name")
            city = non_empty_input("Enter billing city: ", "City")
            state = non_empty_input("Enter billing state: ", "State")
            zip_code = non_empty_input("Enter billing zip code: ", "Zip code")
            payment_methods.append([card_number, street_number, street_name, city, state, zip_code])

            add_another_pm = False
            while True:
                continue_adding = input("Add another payment method? (y/n): ")
                if continue_adding.lower() == 'y':
                    add_another_pm = True
                    break
                elif continue_adding.lower() == 'n':
                    add_another_pm = False
                    break
                else:
                    print("Invalid input.")
        
            if add_another_pm is False:
                break
    
    return payment_methods

# register_client():
# Registers a client to the library
def register_client(dbConn):
    print()
    print("Enter details to register new client:")
    email = non_empty_input("Enter email: ", "Email")
    password = non_empty_input("Enter password: ", "Password")
    first_name = non_empty_input("Enter first name: ", "First name")
    last_name = non_empty_input("Enter last name: ", "Last name")
    
    addresses = get_addresses()  # At least one address must be provided
    payment_methods = get_payment_methods()  # Payment methods are optional

    client_info = (email, password, first_name, last_name, addresses, payment_methods)
    print(f"Registering client: {client_info}")
    objecttier.register_client(dbConn, client_info)

# update_client():
# Updates a client's information
def update_client(dbConn):
    print()
    client_email = input("Enter client's email to update: ")
    if objecttier.exists_client(dbConn, client_email) is False:
        print("No client with this email exists in the system, cancelling...")
        return
    print()
    print("Enter new details for the client (blank to keep current value):")
    password = input("Enter new password (optional): ") or None
    first_name = input("Enter new first name (optional): ") or None
    last_name = input("Enter new last name (optional): ") or None
    addresses = get_addresses()
    payment_methods = get_payment_methods()

    client_updates = (password, first_name, last_name, addresses, payment_methods)
    print(f"Updating client with email {client_email} with the following updates: {client_updates}")
    objecttier.update_client(dbConn, client_email, client_updates)

# delete_client():
# Deletes a client from the library system
def delete_client(dbConn):
    client_email = input("\nEnter client's email to delete: ")
    if objecttier.exists_client(dbConn, client_email) is False:
        print("No client with this email exists in the system, cancelling...")
        return
    print(f"Deleting client: {client_email}")
    objecttier.delete_client(dbConn, client_email)

# Client actions
def search_documents(dbConn):
    print()
    print("Documents in the Library:")
    documents = objecttier.get_documents(dbConn)
    for document in documents:
        print(document.toString())
        print()
    #title_query = input("Enter title to search for: ")
    #search_books(title_query)
    
    
    #pattern = input("Enter [doc] name (wildcards _ and % supported): ")
    #docs = objecttier.get_documents(dbConn, pattern)
    #if docs == None or len(docs) == 0:
        #print()
        #print("# of docs found: 0")
    #elif len(docs) > 100:
        #print()
        #print("# of docs found: ", len(docs))
        #print()
        #print("There are too many docs to display, please narrow your search and try again...")
    #else:
        #print()
        #print("# of docs found: ", len(docs))
        #print()
        #for d in docs:
            #print(f"{d.Title} : {d.Author} ({d.Date})")

def borrow_document(dbConn, client_email):
    doc_id = int(input("Enter document ID to borrow: "))
    fmt = input("Enter document format (1. Physical, 2. Electronic): ")
    fmt = 'physical' if fmt == '1' else 'electronic'
    objecttier.borrow_document(dbConn, client_email, doc_id, fmt)

def return_document(dbConn, client_email):
    view_borrowed_documents(dbConn, client_email)
    doc_id = int(input("Enter document ID to return: "))
    fmt = input("Enter document format (1. Physical, 2. Electronic): ")
    fmt = 'physical' if fmt == '1' else 'electronic'
    objecttier.return_document(dbConn, client_email, doc_id, fmt)

def view_borrowed_documents(dbConn, client_email):
    borrowed = objecttier.get_borrowed(dbConn, client_email)
    for index, docs in enumerate(borrowed, start=1):
        print(f"{index}. {docs.toString()}")

def view_overdue_fees(dbConn, client_email):
    fees = objecttier.get_overdue_fees(dbConn, client_email)
    print(f"Overdue fees: ${fees}")

def pay_overdue_fees(dbConn, client_email):
    print("\nRetrieving payment methods...")
    payment_methods = objecttier.get_payment_methods(dbConn, client_email)
    if not payment_methods:
        print("No payment methods available. Please add a payment method first.")
        return

    print("Select a payment method to pay overdue fees:")
    for index, method in enumerate(payment_methods, start=1):
        print(f"{index}. {method._card_number}")

    try:
        choice = int(input("Enter the number of the payment method you wish to use: "))
        if 1 <= choice <= len(payment_methods):
            selected_method = payment_methods[choice - 1]._card_number
            print(f"Processing payment using: {selected_method}")
            fees = objecttier.get_overdue_fees(dbConn, client_email)
            objecttier.pay_overdue_fees(dbConn, client_email, selected_method, fees)
            print("Payment processed successfully.")
        else:
            print("Invalid selection. Please choose a valid payment method number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def add_payment_method(dbConn, client_email):
    print("\nEnter payment method details:")
    card_number = non_empty_input("Enter card number: ", "Card number")
    street_number = non_empty_input("Enter street number: ", "Street number")
    street_name = non_empty_input("Enter street name: ", "Street name")
    city = non_empty_input("Enter city: ", "City")
    state = non_empty_input("Enter state: ", "State")
    zip_code = non_empty_input("Enter zip code: ", "Zip code")

    pm_info = (card_number, street_number, street_name, city, state, zip_code)
    print(f"Adding payment method for client {client_email}: {pm_info}")
    objecttier.add_payment_method(dbConn, client_email, pm_info)

def remove_payment_method(dbConn, client_email):
    print("\nRetrieving payment methods...")
    payment_methods = objecttier.get_payment_methods(dbConn, client_email)
    if not payment_methods:
        print("No payment methods available. Please add a payment method first.")
        return

    print("Payment methods:")
    for index, method in enumerate(payment_methods, start=1):
        print(f"{index}. {method._card_number}")

    try:
        choice = int(input("Enter the number of the payment method you wish to delete: "))
        if 1 <= choice <= len(payment_methods):
            selected_method = payment_methods[choice - 1]._card_number
            print(f"Deleting {client_email} payment method: {selected_method}")
            objecttier.remove_payment_method(dbConn, client_email, selected_method)
        else:
            print("Invalid selection. Please choose a valid payment method number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def update_payment_method(dbConn, client_email):
    print("\nRetrieving payment methods...")
    payment_methods = objecttier.get_payment_methods(dbConn, client_email)
    if not payment_methods:
        print("No payment methods available. Please add a payment method first.")
        return

    print("Payment methods:")
    for index, method in enumerate(payment_methods, start=1):
        print(f"{index}. {method._card_number}")

    try:
        choice = int(input("Enter the number of the payment method you wish to delete: "))
        if 1 <= choice <= len(payment_methods):
            selected_method = payment_methods[choice - 1]._card_number
            print("\nEnter new details for the payment method (blank to keep current value):")
            card_number = input("Enter new card number: ") or None
            street_number = input("Enter new street number: ") or None
            street_name = input("Enter new street name: ") or None
            city = input("Enter new city: ") or None
            state = input("Enter new stater: ") or None
            zip = input("Enter new zip: ") or None

            pm_updates = (card_number, street_number, street_name, city, state, zip)
            print(f"Updating payment method {choice}. {selected_method} with the following updates: {pm_updates}")
            objecttier.update_payment_method(dbConn, client_email, selected_method)
        else:
            print("Invalid selection. Please choose a valid payment method number.")
    except ValueError:
        print("Invalid input. Please enter a number.")
    
    password = input("Enter new password (optional): ") or None
    first_name = input("Enter new first name (optional): ") or None
    last_name = input("Enter new last name (optional): ") or None
    addresses = get_addresses_update()
    payment_methods = get_payment_methods_update()

    client_updates = (password, first_name, last_name, addresses, payment_methods)
    print(f"Updating client with email {client_email} with the following updates: {client_updates}")
    objecttier.update_client(dbConn, client_email, client_updates)

#######################################
#######################################
#######################################

# Main Program
def main():
    # Load sensitive database information from text file
    file = open("secret.txt", "r")
    dbname = file.readline().split(" ")[1].strip()
    dbuser = file.readline().split(" ")[1].strip()
    dbpass = file.readline().split(" ")[1].strip()
    file.close()

    # Set the connection parameters
    connection = { 'dbname': dbname,
                'user': dbuser,
                'host': '127.0.0.1',
                'password': dbpass,
                'port': 5432 }

    # Connect to the database
    dbConn = psycopg2.connect(**connection)

    # User Interface
    print("** Welcome to the University Library! **")
    while True:
        print()
        # Homepage
        print("Login as:")
        print("1. Librarian")
        print("2. Client")
        print("3. Exit")
        user_type_choice = input("Choose an option: ")

        if user_type_choice == '3': # exit program
            print()
            print("Exiting system...")
            break
        elif user_type_choice in ['1', '2']: # a role was selected
            authenticated, email = authenticate_user(dbConn, "librarian" if user_type_choice == "1" else "client")
            if authenticated and user_type_choice == '1': # librarian role
                librarian_menu(dbConn, email)
            elif authenticated and user_type_choice == '2': # client role
                client_menu(dbConn, email)
            else: # invalid credentials
                print("Invalid login. Please try again.")
        else: # invalid choice
            print("Invalid option. Please try again.")

    return 0

if __name__ == "__main__":
    main()