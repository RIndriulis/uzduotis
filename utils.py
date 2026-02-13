import os

class STATE:
    MAIN = 0
    ADD_NEW_AUTHOR = 1
    ADD_NEW_TITLE = 2
    ADD_NEW_YEAR = 3
    ADD_COPY_PICK = 4
    ADD_COPY_YEAR = 5
    RENT = 6
    RETURN = 7
    FIND = 8
    FIND_RESULT = 9

class PICK:
    NEW_BOOK = 0
    ADD_COPY = 1
    RENT = 2
    RETURN = 3
    FIND = 4
    EXIT = 5

def clear():
    """
    Clears the console screen
    """
    action = lambda: os.system('cls')
    action()

def menu():
    """
    Prints menu options to the screen
    """
    print('0. Buy new book to library')
    print('1. Add book copy to library')
    print('2. Rent a book')
    print('3. Return a book')
    print('4. Find a book')
    print('5. Exit')

def print_info(text):
    """
    Prints info on the screen
    """
    if len(text) > 0:
        print("***"*50)
        print(f"*{' '*(int((150-len(text))/2)-1)}{text}{' '*(int((150-len(text))/2+0.5)-1)}*")
        print("***"*50)
    print("")

def print_book_list(books):
    """
    :param books: list of books
    :type: list of Book
    """
    for i in range(len(books)):
        print(f"{i}. {books[i].author} - {books[i].title}")
    if len(books) == 0:
        print("No books")

def print_inventory_list(books):
    """
    Prints book inventory list
    :param books:  of book inventories
    """
    for i in range(len(books)):
        print(f"{i}. \"{books[i].author} - {books[i].title}\" Release year {books[i].year}, state - {"Rented" if books[i].state==1 else "Available"}")
    if len(books) == 0:
        print("No books found by given phrase")