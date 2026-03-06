from psycopg2 import sql as psysql
from datetime import timedelta
from datetime import date
import datatier

#######################################
### OBJECTTIER CLASSES ################
#######################################
class Address:
    def __init__(self, street_number:str, street_name:str, city:str, state:str, zip:str) -> None:
        self._street_number = street_number
        self._street_name = street_name
        self._city = city
        self._state = state
        self._zip = zip
    
    @property
    def Street_Number(self) -> str:
        return self._street_number
    
    @property
    def Street_Name(self) -> str:
        return self._street_name
    
    @property
    def City(self) -> str:
        return self._city
    
    @property
    def State(self) -> str:
        return self._state
    
    @property
    def Zip(self) -> str:
        return self._zip

    def toString(self) -> str: # concatenate address parts into a single string
        return self._street_number+" "+self._street_name+", "+self._city+", "+self._state+" "+self._zip

    def __eq__(self, other): 
        return self.__dict__ == other.__dict__

class PaymentMethod:
    def __init__(self, card_number:str, card_street_number:str, card_street_name:str, card_city:str, card_state:str, card_zip:str) -> None:
        self._card_number = card_number
        self._card_street_number = card_street_number
        self._card_street_name = card_street_name
        self._card_city = card_city
        self._card_state = card_state
        self._card_zip = card_zip
    
    @property
    def Card_Number(self) -> str:
        return self._card_number

    @property
    def Card_Street_Number(self) -> str:
        return self._card_street_number

    @property
    def Card_Street_Name(self) -> str:
        return self._card_street_name

    @property
    def Card_City(self) -> str:
        return self._card_city

    @property
    def Card_State(self) -> str:
        return self._card_state

    @property
    def Card_Zip(self) -> str:
        return self._card_zip

    def toString(self) -> str:
        return self._card_number + " associated with " + self._card_street_number+" "+self._card_street_name+", "+self._card_city+", "+self._card_state+" "+self._card_zip

class Document:
    def __init__(self, document_id:int, fmt:str, publisher:str, available_copies:int, total_copies:int) -> None:
        self._document_id = document_id
        self._format = fmt
        self._publisher = publisher
        self._available_copies = available_copies
        self._total_copies = total_copies

    @property
    def Document_ID(self) -> int:
        return self._document_id

    @property
    def Format(self) -> str:
        return self._format

    @property
    def Publisher(self) -> str:
        return self._publisher

    @property
    def Available_Copies(self) -> int:
        return self._available_copies

    @property
    def Total_Copies(self) -> int:
        return self._total_copies

class Checkout:
    def __init__(self, document:Document, borrow_date:date) -> None:
        self._document = document
        self._borrow_date = borrow_date
    
    @property
    def Document(self) -> str:
        return self._document

    @property
    def Borrow_Date(self) -> date:
        return self._borrow_date

    def toString(self) -> str:
        str1 = f'Document ID {self._document.Document_ID}\n'
        str2 = f'                       Borrow Date: {self._borrow_date}\n'
        str3 = f'                       Due Date: {self._borrow_date + timedelta(weeks=4)}'
        return str1 + str2 + str3

class Client:
    def __init__(self, email:str, password:str, first_name:str, last_name:str, addresses: list[Address], payment_methods: list[PaymentMethod], checkouts: list[Checkout], overdue_fees: int) -> None:
        self._email = email
        self._password = password
        self._first_name = first_name
        self._last_name = last_name
        self._addresses = addresses
        self._payment_methods = payment_methods
        self._checkouts = checkouts
        self._overdue_fees = overdue_fees
    
    @property
    def Email(self) -> str:
        return self._email
    
    @property
    def Password(self) -> str:
        return self._password

    @property
    def First_Name(self) -> str:
        return self._first_name
    
    @property
    def Last_Name(self) -> str:
        return self._last_name
    
    @property
    def Addresses(self) -> list[Address]:
        return self._addresses

    @property
    def Payment_Methods(self) -> list[PaymentMethod]:
        return self._payment_methods

    @property
    def Checkouts(self) -> list[Checkout]:
        return self._checkouts

    @property
    def Overdue_Fees(self) -> int:
        return self._overdue_fees

    def toString(self) -> str:
        str1 = (f'Email: {self._email}\n'
                f'Password: {self._password}\n'
                f'First Name: {self._first_name}\n'
                f'Last Name: {self._last_name}\n')

        str2 = 'Addresses: '
        for i in range(len(self._addresses)):
            if i == 0:
                str2 += self._addresses[i].toString() + '\n'
            else:
                str2 += '           ' + self._addresses[i].toString() + '\n'

        str3 = 'Payment Methods: '
        if len(self._payment_methods) == 0:
            str3 += 'No payment methods for this client.\n'
        else:
            for i in range(len(self._payment_methods)):
                if i == 0:
                    str3 += self._payment_methods[i].toString() + '\n'
                else:
                    str3 += '                 ' + self._payment_methods[i].toString() + '\n'

        str4 = 'Checked Out Documents: '
        if len(self._checkouts) == 0:
            str4 += 'No checked out documents for this client.\n'
        else:
            for i in range(len(self._checkouts)):
                if i == 0:
                    str4 += self._checkouts[i].toString() + '\n'
                else:
                    str4 += '                       ' + self._checkouts[i].toString() + '\n'

        str5 = f'Overdue Fees: ${self._overdue_fees:,}'
        return str1 + str2 + str3 + str4 + str5

class Author:
    def __init__(self, author_id: int, first_name: str, middle_name: str, last_name: str):
        self._author_id = author_id
        self._first_name = first_name
        self._middle_name = middle_name
        self._last_name = last_name

    @property
    def Author_ID(self) -> int:
        return self._author_id

    @property
    def First_Name(self) -> str:
        return self._first_name

    @property
    def Middle_Name(self) -> str:
        return self._middle_name

    @property
    def Last_Name(self) -> str:
        return self._last_name

    @property
    def Full_Name(self) -> str:
        if self._middle_name:
            return f"{self._first_name} {self._middle_name} {self._last_name}"
        else:
            return f"{self._first_name} {self._last_name}"
    
    def toString(self) -> str:
        return f'{self._first_name} {self._middle_name} {self._last_name}'

class Book(Document):
    def __init__(self, document_id:int, fmt:str, title:str, authors: list[Author], edition:int, publisher:str, year:int, pages:int, isbn:str, available_copies:int, total_copies:int) -> None:
        super().__init__(document_id, fmt, publisher, available_copies, total_copies)
        self._title = title
        self._authors = authors
        self._edition = edition
        self._year = year
        self._pages = pages
        self._isbn = isbn

    @property
    def Title(self) -> str:
        return self._title

    @property
    def Authors(self) -> list[Author]:
        return self._authors

    @property
    def Edition(self) -> int:
        return self._edition

    @property
    def Year(self) -> int:
        return self._year

    @property
    def Pages(self) -> int:
        return self._pages

    @property
    def ISBN(self) -> str:
        return self._isbn

    def toString(self) -> str:
        str1 = (f'Document_ID: {self._document_id}\n'
                f'Format: {self._format}\n'
                f'Type: Book\n'
                f'Title: {self._title}\n')
        str2 = 'Authors: '
        for i in range(len(self._authors)):
            if i == 0:
                str2 += self._authors[i].toString() + '\n'
            else:
                str2 += '         ' + self._authors[i].toString() + '\n'
        str3 = (f'Edition: {self._edition}\n'
                f'Publisher: {self._publisher}\n'
                f'Year: {self._year}\n'
                f'Pages: {self._pages}\n'
                f'ISBN: {self._isbn}\n'
                f'Available Copies: {self._available_copies}\n'
                f'Total Copies: {self._total_copies}')
        return str1 + str2 + str3

class JournalArticle(Document):
    def __init__(self, document_id: int, fmt: str, title: str, authors: list[Author], journal_name: str, issue: str, issue_number: int, publisher: str, year: int, available_copies: int, total_copies: int):
        super().__init__(document_id, fmt, publisher, available_copies, total_copies)
        self._title = title
        self._authors = authors
        self._journal_name = journal_name
        self._issue = issue
        self._issue_number = issue_number
        self._year = year

    @property
    def Title(self) -> str:
        return self._title

    @property
    def Authors(self) -> list[Author]:
        return self._authors

    @property
    def Journal_Name(self) -> str:
        return self._journal_name

    @property
    def Issue(self) -> str:
        return self._issue

    @property
    def Issue_Number(self) -> int:
        return self._issue_number

    @property
    def Year(self) -> int:
        return self._year

    def toString(self) -> str:
        str1 = (f'Document_ID: {self._document_id}\n'
                f'Format: {self._format}\n'
                f'Type: Journal Article\n'
                f'Title: {self._title}\n')
        str2 = 'Authors: '
        for i in range(len(self._authors)):
            if i == 0:
                str2 += self._authors[i].toString() + '\n'
            else:
                str2 += '         ' + self._authors[i].toString() + '\n'
        str3 = (f'Journal Name: {self._journal_name}\n'
                f'Issue: {self._issue}\n'
                f'Issue Number: {self._issue_number}\n'
                f'Publisher: {self._publisher}\n'
                f'Year: {self._year}\n'
                f'Available Copies: {self._available_copies}\n'
                f'Total Copies: {self._total_copies}')
        return str1 + str2 + str3

class Magazine(Document):
    def __init__(self, document_id: int, fmt: str, name: str, month: str, year: int, publisher: str, isbn: str, available_copies: int, total_copies: int):
        super().__init__(document_id, fmt, publisher, available_copies, total_copies)
        self._name = name
        self._month = month
        self._year = year
        self._isbn = isbn

    @property
    def Name(self) -> str:
        return self._name

    @property
    def Month(self) -> str:
        return self._month

    @property
    def Year(self) -> int:
        return self._year

    @property
    def ISBN(self) -> str:
        return self._isbn

    def toString(self) -> str:
        return (f'Document_ID: {self._document_id}\n'
                f'Format: {self._format}\n'
                f'Type: Magazine\n'
                f'Name: {self._name}\n'
                f'Month: {self._month}\n'
                f'Year: {self._year}\n'
                f'Publisher: {self._publisher}\n'
                f'ISBN: {self._isbn}\n'
                f'Available Copies: {self._available_copies}\n'
                f'Total Copies: {self._total_copies}')

#######################################
#######################################
#######################################

#######################################
### CREDENTIAL VERIFICATION ###########
#######################################

# valid_login():
# Verifies that the login information is valid
def valid_login(dbConn, email, password, role):
    sql = psysql.SQL("""
                     SELECT COUNT(*) FROM {table}
                     WHERE email = %s AND password = %s;
                     """).format(table=psysql.Identifier(role))
    sql_result = datatier.select_one_row(dbConn, sql, (email, password))
    is_valid_login = sql_result[0]
    return is_valid_login # returns number of entries matching the email/password combination (either 0 or 1)

#######################################
#######################################
#######################################

#######################################
### HELPER FUNCTIONS ##################
#######################################

# exists_document():
# Checks if a document exists in the database
def exists_document(dbConn, doc_id, doc_fmt):
    sql = """
          SELECT COUNT(*) FROM Document
          WHERE d_id = %s AND format = %s;
          """
    doc_exists = datatier.select_one_row(dbConn, sql, (doc_id, doc_fmt))[0]
    return bool(doc_exists)

# get_document_type():
# Returns the type (book, journal article, magazine) of a document given its ID and format
def get_document_type(dbConn, doc_id, doc_fmt):
    sql1 = """
           SELECT COUNT(*) FROM Book
           WHERE d_id = %s AND format = %s;
           """
    is_book = datatier.select_one_row(dbConn, sql1, (doc_id, doc_fmt))[0]
    if is_book:
        return "book"

    sql2 = """
           SELECT COUNT(*) FROM Journal_Article
           WHERE d_id = %s AND format = %s;
           """
    is_journal_article = datatier.select_one_row(dbConn, sql2, (doc_id, doc_fmt))[0]
    if is_journal_article:
        return "journal_article"

    sql3 = """
           SELECT COUNT(*) FROM Magazine
           WHERE d_id = %s AND format = %s;
           """
    is_magazine = datatier.select_one_row(dbConn, sql3, (doc_id, doc_fmt))[0]
    if is_magazine:
        return "magazine"

    return "invalid"

# get_book():
# Returns a Book object containing its relevant information which is retrieved from the database
def get_book(dbConn, params):
    # SQL Query
    sql1 = """
           SELECT d.d_id, d.format, b.title, b.edition, d.publisher, b.year, b.pages, b.isbn, d.available_copies, d.total_copies
           FROM Document d
           NATURAL JOIN Book b
           WHERE d.d_id = %s AND d.format = %s;
           """
    sql2 = """
           SELECT a.a_id, a.first_name, a.middle_name, a.last_name
           FROM Document_Author da
           NATURAL JOIN Author a
           WHERE da.d_id = %s AND da.format = %s;
           """
    sql1_result = datatier.select_one_row(dbConn, sql1, params)
    sql2_result = datatier.select_n_rows(dbConn, sql2, params)
    authors = []
    for row in sql2_result:
        authors.append(Author(row[0], row[1], row[2], row[3]))
    return Book(sql1_result[0], sql1_result[1], sql1_result[2], authors, sql1_result[3], sql1_result[4], sql1_result[5], sql1_result[6], sql1_result[7], sql1_result[8], sql1_result[9])

# get_journal_article():
# Returns a JournalArticle object containing its relevant information which is retrieved from the database
def get_journal_article(dbConn, params):
    # SQL Query
    sql1 = """
           SELECT d.d_id, d.format, ja.title, ja.journal_name, ja.issue, ja.issue_number, d.publisher, ja.year, d.available_copies, d.total_copies
           FROM Document d
           NATURAL JOIN Journal_Article ja
           WHERE d.d_id = %s AND d.format = %s;
           """
    sql2 = """
           SELECT a.a_id, a.first_name, a.middle_name, a.last_name
           FROM Document_Author da
           NATURAL JOIN Author a
           WHERE da.d_id = %s AND da.format = %s;
           """
    sql1_result = datatier.select_one_row(dbConn, sql1, params)
    sql2_result = datatier.select_n_rows(dbConn, sql2, params)
    authors = []
    for row in sql2_result:
        authors.append(Author(row[0], row[1], row[2], row[3]))
    return JournalArticle(sql1_result[0], sql1_result[1], sql1_result[2], authors, sql1_result[3], sql1_result[4], sql1_result[5], sql1_result[6], sql1_result[7], sql1_result[8], sql1_result[9])

# get_magazine():
# Returns a Magazine object containing its relevant information which is retrieved from the database
def get_magazine(dbConn, params):
    # SQL Query
    sql1 = """
           SELECT d.d_id, d.format, m.name, m.month, m.year, d.publisher, m.isbn, d.available_copies, d.total_copies
           FROM Document d
           NATURAL JOIN Magazine m
           WHERE d.d_id = %s AND d.format = %s;
           """
    row = datatier.select_one_row(dbConn, sql1, params)
    return Magazine(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8])

# num_documents():
# Returns the number of documents present in the database
def num_documents(dbConn):
    sql = """
          SELECT COUNT(DISTINCT d_id) FROM Document;
          """
    return datatier.select_one_row(dbConn, sql)[0]

# num_authors():
# Returns the number of authors present in the database
def num_authors(dbConn):
    sql = """
          SELECT COUNT(*) FROM Author;
          """
    return datatier.select_one_row(dbConn, sql)[0]

# exists_author():
# Returns whether an author with the given name exists; if it does, return their Author ID
def exists_author(dbConn, names): 
    sql = """
          SELECT a_id FROM Author
          WHERE first_name = %s
          AND middle_name = %s
          AND last_name = %s
          """
    return datatier.select_one_row(dbConn, sql, names)

# doc_author_ids
# Returns a list of author IDs for the authors of a given document
def doc_author_ids(dbConn, doc_id, fmt):
    sql = """
          SELECT a_id FROM Document_Author
          WHERE d_id = %s AND format = %s;
          """
    sql_result = datatier.select_n_rows(dbConn, sql, (doc_id, fmt))

    ids = []
    for row in sql_result:
        ids.append(row[0])
    return ids

# exists_client():
# Checks if a client exists in the database
def exists_client(dbConn, client_email):
    sql = """
          SELECT COUNT(*) FROM Client
          WHERE email = %s;
          """
    client_exists = datatier.select_one_row(dbConn, sql, (client_email,))[0]
    return bool(client_exists)

#######################################
#######################################
#######################################

#######################################
### ACTION FUNCTIONS ##################
#######################################

# Librarian actions

# get_documents():
# Returns a list of Document objects of the documents in the database
def get_documents(dbConn):
    sql1 = """
           SELECT d_id, format FROM Document
           ORDER BY d_id ASC, format DESC;
           """
    sql1_result = datatier.select_n_rows(dbConn, sql1)

    documents = []
    for row in sql1_result:
        doc_id = row[0]
        doc_fmt = row[1]
        doc_type = get_document_type(dbConn, doc_id, doc_fmt)

        if doc_type == "book":
            documents.append(get_book(dbConn, (doc_id, doc_fmt)))
        elif doc_type == "journal_article":
            documents.append(get_journal_article(dbConn, (doc_id, doc_fmt)))
        else: # magazine
            documents.append(get_magazine(dbConn, (doc_id, doc_fmt)))

    return documents              

# add_book():
# Adds a book to the database
def add_book(dbConn, book_info): # book_info = (format, publisher, total_copies, title, edition, year, pages, isbn, list of authors in form [["firstname", "middlename", "lastname"], ["firstname", "middlename", "lastname"], etc.])
    new_document_id = num_documents(dbConn)
    sql1 = """
           INSERT INTO Document (d_id, format, publisher, available_copies, total_copies)
           VALUES (%s, %s, %s, %s, %s);

           INSERT INTO Book (d_id, format, title, edition, year, pages, isbn)
           VALUES (%s, %s, %s, %s, %s, %s, %s);
           """
    datatier.perform_action(dbConn, sql1, (new_document_id, book_info[0], book_info[1], book_info[2], book_info[2], new_document_id, book_info[0], book_info[3], book_info[4], book_info[5], book_info[6], book_info[7]))

    sql2 = """
           INSERT INTO Author (a_id, first_name, middle_name, last_name) 
           VALUES (%s, %s, %s, %s);
           """
    sql3 = """
           INSERT INTO Document_Author (d_id, format, a_id)
           VALUES (%s, %s, %s); 
           """
    for author_names in book_info[8]:
        existing_author = exists_author(dbConn, author_names) # will be empty tuple if author doesnt exist
        if len(existing_author) > 0:
            datatier.perform_action(dbConn, sql3, (new_document_id, book_info[0], existing_author[0]))
        else:
            new_author_id = num_authors(dbConn)
            datatier.perform_action(dbConn, sql2, (new_author_id, author_names[0], author_names[1], author_names[2]))
            datatier.perform_action(dbConn, sql3, (new_document_id, book_info[0], new_author_id))

# add_journal_article():
# Adds a journal article to the database
def add_journal_article(dbConn, ja_info): # ja_info = (format, publisher, available_copies, total_copies, title, journal_name, issue, issue_number, year, list of authors in form [["firstname", "middlename", "lastname"], ["firstname", "middlename", "lastname"], etc.])
    new_document_id = num_documents(dbConn)
    sql1 = """
           INSERT INTO Document (d_id, format, publisher, available_copies, total_copies)
           VALUES (%s, %s, %s, %s, %s);

           INSERT INTO Journal_Article (d_id, format, title, journal_name, issue, issue_number, year)
           VALUES (%s, %s, %s, %s, %s, %s, %s);
           """
    datatier.perform_action(dbConn, sql1, (new_document_id, ja_info[0], ja_info[1], ja_info[2], ja_info[2], new_document_id, ja_info[0], ja_info[3], ja_info[4], ja_info[5], ja_info[6], ja_info[7]))

    sql2 = """
           INSERT INTO Author (a_id, first_name, middle_name, last_name) 
           VALUES (%s, %s, %s, %s);
           """
    sql3 = """
           INSERT INTO Document_Author (d_id, format, a_id)
           VALUES (%s, %s, %s); 
           """
    for author_names in ja_info[8]:
        existing_author = exists_author(dbConn, author_names) # will be empty tuple if author doesnt exist
        if len(existing_author) > 0:
            datatier.perform_action(dbConn, sql3, (new_document_id, ja_info[0], existing_author[0]))
        else:
            new_author_id = num_authors(dbConn)
            datatier.perform_action(dbConn, sql2, (new_author_id, author_names[0], author_names[1], author_names[2]))
            datatier.perform_action(dbConn, sql3, (new_document_id, ja_info[0], new_author_id))

# add_magazine():
# Adds a magazine to the database
def add_magazine(dbConn, mag_info): # mag_info = (format, publisher, available_copies, total_copies, name, month, year, isbn)
    new_document_id = num_documents(dbConn)
    sql1 = """
           INSERT INTO Document (d_id, format, publisher, available_copies, total_copies)
           VALUES (%s, %s, %s, %s, %s);

           INSERT INTO Magazine (d_id, format, name, month, year, isbn)
           VALUES (%s, %s, %s, %s, %s, %s, %s);
           """
    datatier.perform_action(dbConn, sql1, (new_document_id, mag_info[0], mag_info[1], mag_info[2], mag_info[2], new_document_id, mag_info[0], mag_info[3], mag_info[4], mag_info[5], mag_info[6]))

# update_book():
# Updates the information for a book
def update_book(dbConn, doc_id, fmt, book_updates): # book_updates = (publisher, title, edition, year, pages, isbn, list of authors in form [["firstname", "middlename", "lastname"], ["firstname", "middlename", "lastname"], etc.]) pass None for a specific parameter if you do not want to change it
    book = get_book(dbConn, (doc_id, fmt))
    publisher = book.Publisher
    title = book.Title
    edition = book.Edition
    year = book.Year
    pages = book.Pages
    isbn = book.ISBN

    if book_updates[0] is not None: publisher = book_updates[0]
    if book_updates[1] is not None: title = book_updates[1]
    if book_updates[2] is not None: edition = book_updates[2]
    if book_updates[3] is not None: year = book_updates[3]
    if book_updates[4] is not None: pages = book_updates[4]
    if book_updates[5] is not None: isbn = book_updates[5]

    sql1 = """
           UPDATE Document
           SET publisher = %s
           WHERE d_id = %s AND format = %s;

           UPDATE Book
           SET title = %s, edition = %s, year = %s, pages = %s, isbn = %s
           WHERE d_id = %s AND format = %s;
           """
    datatier.perform_action(dbConn, sql1, (publisher, doc_id, fmt, title, edition, year, pages, isbn, doc_id, fmt))

    if book_updates[6] is not None:
        sql2 = """
               INSERT INTO Author (a_id, first_name, middle_name, last_name) 
               VALUES (%s, %s, %s, %s);

               INSERT INTO Document_Author (d_id, format, a_id)
               VALUES (%s, %s, %s);
               """
        sql3 = """
               DELETE FROM Document_Author
               WHERE d_id = %s AND format = %s AND a_id = %s; 
               """
        ids_to_remove = doc_author_ids(dbConn, doc_id, fmt)
        for author_names in book_updates[6]:
            existing_author = exists_author(dbConn, author_names)
            if len(existing_author) > 0: # author exists
                ids_to_remove.remove(existing_author[0])
            else: # author needs to be added
                new_author_id = num_authors(dbConn)
                datatier.perform_action(dbConn, sql2, (new_author_id, author_names[0], author_names[1], author_names[2], doc_id, fmt, new_author_id))
        for author_id in ids_to_remove:
            datatier.perform_action(dbConn, sql3, (doc_id, fmt, author_id))

# update_journal_article():
# Updates the information for a journal article
def update_journal_article(dbConn, doc_id, fmt, ja_updates): # ja_updates = (publisher, title, journal_name, issue, issue_number, year, list of authors in form [["firstname", "middlename", "lastname"], ["firstname", "middlename", "lastname"], etc.]) pass None for a specific parameter if you do not want to change it
    ja = get_journal_article(dbConn, (doc_id, fmt))
    publisher = ja.Publisher
    title = ja.Title
    journal_name = ja.Journal_Name
    issue = ja.Issue
    issue_number = ja.Issue_Number
    year = ja.Year

    if ja_updates[0] is not None: publisher = ja_updates[0]
    if ja_updates[1] is not None: title = ja_updates[1]
    if ja_updates[2] is not None: journal_name = ja_updates[2]
    if ja_updates[3] is not None: issue = ja_updates[3]
    if ja_updates[4] is not None: issue_number = ja_updates[4]
    if ja_updates[5] is not None: year = ja_updates[5]

    sql1 = """
           UPDATE Document
           SET publisher = %s
           WHERE d_id = %s AND format = %s;

           UPDATE Journal_Article
           SET title = %s, journal_name = %s, issue = %s, issue_number = %s, year = %s
           WHERE d_id = %s AND format = %s;
           """
    datatier.perform_action(dbConn, sql1, (publisher, doc_id, fmt, title, journal_name, issue, issue_number, year, doc_id, fmt))

    if ja_updates[6] is not None:
        sql2 = """
               INSERT INTO Author (a_id, first_name, middle_name, last_name) 
               VALUES (%s, %s, %s, %s);

               INSERT INTO Document_Author (d_id, format, a_id)
               VALUES (%s, %s, %s);
               """
        sql3 = """
               DELETE FROM Document_Author
               WHERE d_id = %s AND format = %s AND a_id = %s; 
               """
        ids_to_remove = doc_author_ids(dbConn, doc_id, fmt)
        for author_names in ja_updates[6]:
            existing_author = exists_author(dbConn, author_names)
            if len(existing_author) > 0: # author exists
                ids_to_remove.remove(existing_author[0])
            else: # author needs to be added
                new_author_id = num_authors(dbConn)
                datatier.perform_action(dbConn, sql2, (new_author_id, author_names[0], author_names[1], author_names[2], doc_id, fmt, new_author_id))
        for author_id in ids_to_remove:
            datatier.perform_action(dbConn, sql3, (doc_id, fmt, author_id))

# update_magazine():
# Updates the information for a magazine
def update_magazine(dbConn, doc_id, fmt, mag_updates): # mag_updates = (publisher, name, month, year, isbn) pass None for a specific parameter if you do not want to change it
    mag = get_magazine(dbConn, (doc_id, fmt))
    publisher = mag.Publisher
    name = mag.Name
    month = mag.Month
    year = mag.Year
    isbn = mag.ISBN

    if mag_updates[0] is not None: publisher = mag_updates[0]
    if mag_updates[1] is not None: name = mag_updates[1]
    if mag_updates[2] is not None: month = mag_updates[2]
    if mag_updates[3] is not None: year = mag_updates[3]
    if mag_updates[4] is not None: isbn = mag_updates[4]

    sql1 = """
           UPDATE Document
           SET publisher = %s
           WHERE d_id = %s AND format = %s;

           UPDATE Magazine
           SET name = %s, month = %s, year = %s, isbn = %s
           WHERE d_id = %s AND format = %s;
           """
    datatier.perform_action(dbConn, sql1, (publisher, doc_id, fmt, name, month, year, isbn, doc_id, fmt))

# add_copies():
# Adds copies of a document
def add_copies(dbConn, doc_id, fmt, num_copies_to_add):
    sql1 = """
          SELECT available_copies, total_copies FROM Document
          WHERE d_id = %s AND format = %s;
          """
    document_copies = datatier.select_one_row(dbConn, sql1, (doc_id, fmt))
    available_copies = document_copies[0]
    total_copies = document_copies[1]

    sql2 = """
           UPDATE Document
           SET available_copies = %s, total_copies = %s
           WHERE d_id = %s AND format = %s;
           """
    datatier.perform_action(dbConn, sql2, ((available_copies + num_copies_to_add), (total_copies + num_copies_to_add), doc_id, fmt))

# delete_copies():
# Deletes copies of a document
def delete_copies(dbConn, doc_id, fmt, num_copies_to_delete):
    sql1 = """
          SELECT available_copies, total_copies FROM Document
          WHERE d_id = %s AND format = %s;
          """
    document_copies = datatier.select_one_row(dbConn, sql1, (doc_id, fmt))
    available_copies = document_copies[0]
    total_copies = document_copies[1]
    checkout_copies = total_copies - available_copies
    
    if total_copies - num_copies_to_delete < 0:
        print('Cannot delete more copies than there already exists.')
        return
    elif total_copies - num_copies_to_delete < checkout_copies:
        print('Cannot delete copies that are currently being borrowed by Clients.')
        return

    sql2 = """
           UPDATE Document
           SET available_copies = %s, total_copies = %s
           WHERE d_id = %s AND format = %s;
           """
    datatier.perform_action(dbConn, sql2, ((available_copies - num_copies_to_delete), (total_copies - num_copies_to_delete), doc_id, fmt))

# get_clients():
# Returns a list of Client objects of the clients in the database
def get_clients(dbConn):
    # SQL Query
    sql1 = """
           SELECT * FROM Client c
           ORDER BY c.email ASC;
           """ # gets the clients in the database
    sql2 = """
           SELECT ca.street_number, ca.street_name, ca.city, ca.state, ca.zip FROM Client c
           NATURAL JOIN Client_Address ca
           WHERE c.email = %s;
           """ # gets the addresses for a particular client
    sql3 = """
           SELECT pm.card_number, pm.card_street_number, pm.card_street_name, pm.card_city, pm.card_state, pm.card_zip FROM Client c
           NATURAL JOIN Payment_Method pm
           WHERE c.email = %s;
           """ # gets the payment methods for a particular client, if any
    sql4 = """
           SELECT co.d_id, co.format, co.borrow_date FROM Client c
           NATURAL JOIN Checkout co
           WHERE c.email = %s;
           """ # gets the checked out items of the client


    # Call Datatier Function
    sql1_result = datatier.select_n_rows(dbConn, sql1)

    if sql1_result is None or len(sql1_result) == 0: # error occured or empty list
        return []
   
    # Form and Return List of Clients
    Clients = []

    for row in sql1_result:
        email = row[0]

        sql2_result = datatier.select_n_rows(dbConn, sql2, (email,))
        addresses = []
        for sql2_row in sql2_result:
            addresses.append(Address(sql2_row[0], sql2_row[1], sql2_row[2], sql2_row[3], sql2_row[4]))

        sql3_result = datatier.select_n_rows(dbConn, sql3, (email,))
        payment_methods = []
        for sql3_row in sql3_result:
            payment_methods.append(PaymentMethod(sql3_row[0], sql3_row[1], sql3_row[2], sql3_row[3], sql3_row[4], sql3_row[5]))

        sql4_result = datatier.select_n_rows(dbConn, sql4, (email,))
        checkouts = []
        for sql4_row in sql4_result:
            sql5 = """
                   SELECT * FROM Document d
                   NATURAL JOIN Book b
                   WHERE d.d_id = %s AND d.format = %s;
                   """ # check if it is a book
            sql5_result = datatier.select_one_row(dbConn, sql5, (sql4_row[0], sql4_row[1]))
            sql6 = """
                   SELECT * FROM Document d
                   NATURAL JOIN Journal_Article ja
                   WHERE d.d_id = %s AND d.format = %s;
                   """ # check if it is a journal article
            sql6_result = datatier.select_one_row(dbConn, sql6, (sql4_row[0], sql4_row[1]))
            sql7 = """
                   SELECT * FROM Document d
                   NATURAL JOIN Magazine m
                   WHERE d.d_id = %s AND d.format = %s;
                   """ # check if it is a magazine
            sql7_result = datatier.select_one_row(dbConn, sql7, (sql4_row[0], sql4_row[1]))
            
            if len(sql5_result) != 0:
                document = get_book(dbConn, (sql4_row[0], sql4_row[1]))
                checkouts.append(Checkout(document, sql4_row[2]))
            elif len(sql6_result) != 0:
                document = get_journal_article(dbConn, (sql4_row[0], sql4_row[1]))
                checkouts.append(Checkout(document, sql4_row[2]))
            else:
                document = get_magazine(dbConn, (sql4_row[0], sql4_row[1]))
                checkouts.append(Checkout(document, sql4_row[2]))

        client = Client(row[0], row[1], row[2], row[3], addresses, payment_methods, checkouts, row[4])
        Clients.append(client)

    # Return the list of Clients
    return Clients

# register_client():
# Register a client to the library system
def register_client(dbConn, client_info): # client_info = (email, password, first_name, last_name, list of addresses in form [[street_number, street_name, city, state, zip], etc.], list of payment methods in form [[card number, street_number, street_name, city, state, zip], etc.])
    sql1 = """
           INSERT INTO Client (email, password, first_name, last_name)
           VALUES (%s, %s, %s, %s);
           """
    sql2 = """
           INSERT INTO Client_Address (email, street_number, street_name, city, state, zip)
           VALUES (%s, %s, %s, %s, %s, %s);
           """
    sql3 = """
           INSERT INTO Payment_Method (email, card_number, card_street_number, card_street_name, card_city, card_state, card_zip)
           VALUES (%s, %s, %s, %s, %s, %s, %s);
           """

    datatier.perform_action(dbConn, sql1, (client_info[0], client_info[1], client_info[2], client_info[3])) # Add to Client table

    for address in client_info[4]:
        datatier.perform_action(dbConn, sql2, (client_info[0], address[0], address[1], address[2], address[3], address[4])) # Add to Address table

    for payment_method in client_info[5]:
        datatier.perform_action(dbConn, sql3, (client_info[0], payment_method[0], payment_method[1], payment_method[2], payment_method[3], payment_method[4], payment_method[5])) # Add to Payment Methods table  

# update_client():
# Updates the information for a client in the system
def update_client(dbConn, client_email, client_updates): # client_updates = (password, first_name, last_name, list of addresses in form [[street_number, street_name, city, state, zip], etc.], list of payment methods in form [[card number, street_number, street_name, city, state, zip], etc.]) pass None for a specific parameter if you do not want to change it
    sql1 = """
           SELECT c.password, c.first_name, c.last_name FROM Client c
           WHERE c.email = %s;
           """ # gets the client and their information
    client = datatier.select_one_row(dbConn, sql1, (client_email,))
    
    password = client[0]
    first_name = client[1]
    last_name = client[2]

    if client_updates[0] is not None: password = client_updates[0]
    if client_updates[1] is not None: first_name = client_updates[1]
    if client_updates[2] is not None: last_name = client_updates[2]

    sql2 = """
           UPDATE Client
           SET password = %s, first_name = %s, last_name = %s
           WHERE email = %s;
           """
    datatier.perform_action(dbConn, sql2, (password, first_name, last_name))

    if client_updates[3] is not []: # Addresses
        sql3 = """
               DELETE FROM Client_Address
               WHERE email = %s;
               """
        sql4 = """
               INSERT INTO Client_Address (email, street_number, street_name, city, state, zip) 
               VALUES (%s, %s, %s, %s, %s, %s);
               """
        datatier.perform_action(dbConn, sql3, (client_email,))
        for address in client_updates[3]:
            datatier.perform_action(dbConn, sql4, (client_email, address[0], address[1], address[2], address[3], address[4]))

    if client_updates[4] is not []: # Payment Methods
        sql5 = """
               DELETE FROM Payment_Method
               WHERE email = %s;
               """
        sql6 = """
               INSERT INTO Payment_Method (email, card_number, card_street_number, card_street_name, card_city, card_state, card_zip) 
               VALUES (%s, %s, %s, %s, %s, %s, %s);
               """
        datatier.perform_action(dbConn, sql5, (client_email,))
        for payment_method in client_updates[4]:
            datatier.perform_action(dbConn, sql6, (client_email, payment_method[0], payment_method[1], payment_method[2], payment_method[3], payment_method[4], payment_method[5]))

# delete_client():
# Deletes a client from the system
def delete_client(dbConn, client_email):
    sql = """
          DELETE FROM Payment_Method
          WHERE email = %s;

          DELETE FROM Checkout
          WHERE email = %s;

          DELETE FROM Client_Address
          WHERE email = %s;

          DELETE FROM Client
          WHERE email = %s;
          """
    datatier.perform_action(dbConn, sql, (client_email, client_email, client_email, client_email))

# Client actions

# search_documents():
# Searches the library catalog given the search criteria
def search_documents():
    return

# borrow_document():
# Borrows a document from the library
def borrow_document(dbConn, client_email, doc_id, fmt): # fmt = format
    sql1 = """
           SELECT available_copies FROM Document
           WHERE d_id = %s AND format = %s;
           """
    sql1_result = datatier.select_one_row(dbConn, sql1, (doc_id, fmt))
    if len(sql1_result) == 0:
        print('Invalid Document ID and/or Format.')
        return
    sql2 = """
           UPDATE Document
           SET available_copies = %s
           WHERE d_id = %s AND format = %s;
           """
    sql3 = """
           INSERT INTO Checkout (email, d_id, format, borrow_date)
           VALUES (%s, %s, %s, %s);
           """
    available_copies = sql1_result[0]
    if available_copies == 0:
        print('No available copies.')
        return
    datatier.perform_action(dbConn, sql2, (available_copies - 1, doc_id, fmt))
    datatier.perform_action(dbConn, sql3, (client_email, doc_id, fmt, date.today()))

# get_borrowed():
# Returns a list of the borrowed documents of a given client
def get_borrowed(dbConn, client_email):
    sql1 = """
           SELECT co.d_id, co.format, co.borrow_date FROM Checkout co
           WHERE co.email = %s;
           """ # gets the checked out items of the client
    
    sql1_result = datatier.select_n_rows(dbConn, sql1, (client_email,))
    checkouts = []
    for sql1_row in sql1_result:
        sql2 = """
                SELECT * FROM Document d
                NATURAL JOIN Book b
                WHERE d.d_id = %s AND d.format = %s;
                """ # check if it is a book
        sql2_result = datatier.select_one_row(dbConn, sql2, (sql1_row[0], sql1_row[1]))
        sql3 = """
                SELECT * FROM Document d
                NATURAL JOIN Journal_Article ja
                WHERE d.d_id = %s AND d.format = %s;
                """ # check if it is a journal article
        sql3_result = datatier.select_one_row(dbConn, sql3, (sql1_row[0], sql1_row[1]))
        sql4 = """
                SELECT * FROM Document d
                NATURAL JOIN Magazine m
                WHERE d.d_id = %s AND d.format = %s;
                """ # check if it is a magazine
        sql4_result = datatier.select_one_row(dbConn, sql4, (sql1_row[0], sql1_row[1]))
            
        if len(sql2_result) != 0:
            document = get_book(dbConn, (sql1_row[0], sql1_row[1]))
            checkouts.append(Checkout(document, sql1_row[2]))
        elif len(sql3_result) != 0:
            document = get_journal_article(dbConn, (sql1_row[0], sql1_row[1]))
            checkouts.append(Checkout(document, sql1_row[2]))
        else:
            document = get_magazine(dbConn, (sql1_row[0], sql1_row[1]))
            checkouts.append(Checkout(document, sql1_row[2]))
    return checkouts

# return_document():
# Returns a borrowed document to the library
def return_document(dbConn, client_email, doc_id, fmt):
    sql1 = """
           SELECT borrow_date FROM Checkout
           WHERE email = %s AND d_id = %s AND format = %s;
           """
    sql2 = """
           UPDATE Client
           SET overdue_fees = %s
           WHERE email = %s;
           """
    sql3 = """
           DELETE FROM Checkout
           WHERE email = %s AND d_id = %s AND format = %s;
           """
    sql4 = """
           SELECT available_copies FROM Document
           WHERE d_id = %s AND format = %s;
           """
    sql5 = """
           UPDATE Document
           SET available_copies = %s
           WHERE d_id = %s AND format = %s;
           """
    sql1_result = datatier.select_one_row(dbConn, sql1, (client_email, doc_id, fmt))
    borrow_date = sql1_result[0]
    due_date = borrow_date + timedelta(weeks=4)
    if due_date < date.today():
        weeks_past_due = ((date.today() - due_date).days) / 7
        overdue_fees = get_overdue_fees(dbConn, client_email) # client's current overdue fees
        overdue_fees_to_add = 5 * weeks_past_due
        datatier.perform_action(dbConn, sql2, (overdue_fees + overdue_fees_to_add, client_email)) # add to client's overdue fees 
    datatier.perform_action(dbConn, sql3, (client_email, doc_id, fmt))
    new_available_copies = datatier.select_one_row(dbConn, sql4, (doc_id, fmt))[0] + 1
    datatier.perform_action(dbConn, sql5, (new_available_copies, doc_id, fmt))

# get_overdue_fees():
# Retrieves the overdue fees the client has
def get_overdue_fees(dbConn, client_email):
    sql = """
          SELECT overdue_fees FROM Client
          WHERE email = %s;
          """
    return datatier.select_one_row(dbConn, sql, (client_email,))[0]

# pay_overdue_fees():
# Pays the overdue fees of a client's account using one of their payment methods
def pay_overdue_fees(dbConn, client_email, card_number, payment_amt): # prevent a negative payment amount in main.py
    overdue_fees = get_overdue_fees(dbConn, client_email)
    payment = payment_amt
    if payment_amt > overdue_fees:
        print(f"You tried to pay ${payment_amt:,} when you only owe ${overdue_fees:,}. ${overdue_fees:,} will be taken out your account.")
        payment = overdue_fees
    sql = """
          UPDATE Client
          SET overdue_fees = %s
          WHERE email = %s;
          """
    datatier.perform_action(dbConn, sql, (overdue_fees - payment, client_email)) 

# add_payment_method():
# Adds a payment method to a client
def add_payment_method(dbConn, client_email, pm_info): # pm_info = (card number, street_number, street_name, city, state, zip)
    sql = """
          INSERT INTO Payment_Method (email, card_number, card_street_number, card_street_name, card_city, card_state, card_zip) 
          VALUES (%s, %s, %s, %s, %s, %s, %s);
          """ 
    datatier.perform_action(dbConn, sql, (client_email, pm_info[0], pm_info[1], pm_info[2], pm_info[3], pm_info[4], pm_info[5]))

# update_payment_method():
# Updates a payment method of a client
def update_payment_method(dbConn, client_email, old_card_number, pm_updates): # pm_updates = (card number, street_number, street_name, city, state, zip), if you don't want to change something pass in None
    sql1 = """
           SELECT pm.card_number, pm.card_street_number, pm.card_street_name, pm.card_city, pm.card_state, pm.card_zip FROM Payment_Method pm
           WHERE pm.email = %s AND pm.card_number = %s;
           """ # gets the payment method and its information
    payment_method = datatier.select_one_row(dbConn, sql1, (client_email, old_card_number))
    
    card_number = payment_method[0]
    street_number = payment_method[1]
    street_name = payment_method[2]
    city = payment_method[3]
    state = payment_method[4]
    zipcode = payment_method[5]


    if pm_updates[0] is not None: card_number = pm_updates[0]
    if pm_updates[1] is not None: street_number = pm_updates[1]
    if pm_updates[2] is not None: street_name = pm_updates[2]
    if pm_updates[3] is not None: city = pm_updates[3]
    if pm_updates[4] is not None: state = pm_updates[4]
    if pm_updates[5] is not None: zipcode = pm_updates[5]

    sql2 = """
           UPDATE Payment_Method
           SET card_number = %s, card_street_number = %s, card_street_name = %s, card_city = %s, card_state = %s, card_zip = %s
           WHERE email = %s AND card_number = %s;
           """
    datatier.perform_action(dbConn, sql2, (card_number, street_number, street_name, city, state, zipcode))

# remove_payment_method():
# Removes a payment method from a client's account
def remove_payment_method(dbConn, client_email, card_number):
    sql = """
          DELETE FROM Payment_Method
          WHERE email = %s AND card_number = %s
          """
    datatier.perform_action(dbConn, sql, (client_email, card_number))

# get_payment_methods():
# Returns a list of PaymentMethod objects of the payment methods of a client
def get_payment_methods(dbConn, client_email):
    sql = """
          SELECT pm.card_number, pm.card_street_number, pm.card_street_name, pm.card_city, pm.card_state, pm.card_zip FROM Payment_Method pm
          WHERE pm.email = %s;
          """ # gets the payment methods of the client, if any, if not then returns empty list
    sql_result = datatier.select_n_rows(dbConn, sql, (client_email,))
    payment_methods = []
    for row in sql_result:
        payment_methods.append(PaymentMethod(sql3_row[0], sql3_row[1], sql3_row[2], sql3_row[3], sql3_row[4], sql3_row[5]))

    return payment_methods

#######################################
#######################################
#######################################