from database.datastore import Database
from library import Library
from utils import *


class Gui:
    """
    Console test suite for book library
    """
    def __init__(self, filename):
        self.db = Database(filename)
        self.library = Library(self.db)
        self.state = STATE.MAIN
        self.running = True
        self.pick_text = "Pick one: "
        self.info_text = ""

        """
        Temporary input stores
        """
        self.input0 = ""
        self.input1 = ""
        self.input_num = 0

    def draw(self):
        """
        Prints console text to the screen
        """
        match self.state:
            case STATE.MAIN:
                clear()
                menu()
                print_info(self.info_text)
                return
            case STATE.ADD_NEW_AUTHOR:
                clear()
            case STATE.ADD_NEW_TITLE:
                pass
            case STATE.ADD_NEW_YEAR:
                pass
            case STATE.ADD_COPY_PICK:
                clear()
                books = self.library.get_all_books()
                print_book_list(books)
                print_info(self.info_text)
            case STATE.ADD_COPY_YEAR:
                clear()
                print_info(self.info_text)
            case STATE.FIND:
                clear()
                print_info(self.info_text)
            case STATE.FIND_RESULT:
                clear()
                inventory = self.library.search_books(self.input0)
                print_inventory_list(inventory)
                print_info(self.info_text)
            case STATE.RENT:
                clear()
                books = self.library.get_all_books()
                print_book_list(books)
                print_info(self.info_text)
            case STATE.RETURN:
                clear()
                books = self.library.get_all_books()
                print_book_list(books)
                print_info(self.info_text)

    def valid_num_input(self, command):
        """
        Validates input for command
        :param command: str castable to int
        :return: error bool and int cast from str
        :rtype: bool, int
        """
        num = 0
        try:
            num = int(command)
        except ValueError:
            self.info_text = "Invalid input!"
            return False, num
        return True, num

    def update(self, command):
        """
        Updates state depending on choice
        :param command: input int string
        :type command: str
        """
        self.info_text = ""
        if command == 'exit':
            self.running = False
        if command == 'help':
            self.info_text = "You can do it! We believe in you!"
            return
        if self.state == STATE.FIND_RESULT and command == "new":
            self.state = STATE.FIND
            self.info_text = "Find book!"
            self.pick_text = "Search phrase: "
            return

        match self.state: #Text input states
            case STATE.ADD_NEW_AUTHOR:
                if len(command) == 0:
                    self.info_text = "Author name can't be empty"
                    return
                self.input0 = command
                self.pick_text = "Write book title: "
                self.state = STATE.ADD_NEW_TITLE
                return
            case STATE.ADD_NEW_TITLE:
                self.pick_text = "Write book release year: "
                self.input1 = command
                self.state = STATE.ADD_NEW_YEAR
                return
            case STATE.ADD_NEW_YEAR:
                self.pick_text = "Pick one: "
                self.info_text = self.library.create_book(author=self.input0, title=self.input1, year=command)
                self.state = STATE.MAIN
                return
            case STATE.FIND:
                if len(command) == 0:
                    self.info_text = "Search phrase can't be empty"
                    return
                self.input0 = command
                self.info_text = "Search for containing text in book author or/and title"
                self.pick_text = "pick one or type \"new\" for new search: "
                self.state = STATE.FIND_RESULT
                return
            case STATE.FIND_RESULT:
                valid, num = self.valid_num_input(command)
                if not valid:
                    return
                inventory = self.library.search_books(self.input0)
                if len(inventory) - 1 < num or num < 0:
                    self.info_text = "Pick not in range!"
                    return
                if inventory[num].state == 1:
                    self.info_text = "Book not available. Pick another."
                    return
                self.info_text = self.library.rent_a_book(inventory[num])
                self.pick_text = "Pick one: "
                self.state = STATE.MAIN
            case STATE.MAIN: #Integer input states
                valid, num = self.valid_num_input(command)
                if not valid:
                    return
                match num:
                    case PICK.NEW_BOOK:
                        self.state = STATE.ADD_NEW_AUTHOR
                        self.pick_text = "Write book author name: "
                        return
                    case PICK.ADD_COPY:
                        self.state = STATE.ADD_COPY_PICK
                        self.info_text = "Pick book to copy!"
                        self.pick_text = ": "
                        return
                    case PICK.RENT:
                        self.state = STATE.RENT
                        self.info_text = "Pick book to rent!"
                        return
                    case PICK.RETURN:
                        self.state = STATE.RETURN
                        self.info_text = "Pick book to return!"
                        return
                    case PICK.EXIT:
                        clear()
                        self.info_text = "Bye!"
                        print_info(self.info_text)
                        self.running = False
                    case PICK.FIND:
                        self.state = STATE.FIND
                        self.info_text = "Find book!"
                        self.pick_text = "Search phrase: "
                        return
                self.info_text = "Command not found!"
            case STATE.RENT:
                valid, num = self.valid_num_input(command)
                if not valid:
                    return
                books = self.library.get_all_books()
                if len(books) - 1 < num or num < 0:
                    self.info_text = "Pick not in range!"
                    return
                self.info_text = self.library.rent_a_book(books[num])
                self.state = STATE.MAIN
                return
            case STATE.RETURN:
                valid, num = self.valid_num_input(command)
                if not valid:
                    return
                books = self.library.get_all_books()
                if len(books) - 1 < num or num < 0:
                    self.info_text = "Pick not in range!"
                    return
                self.info_text = self.library.return_book(books[num])
                self.state = STATE.MAIN
                return
            case STATE.ADD_COPY_PICK:
                valid, num = self.valid_num_input(command)
                if not valid:
                    return
                books = self.library.get_all_books()
                if len(books) - 1 < num or num < 0:
                    self.info_text = "Pick not in range!"
                    return
                self.input_num = num
                self.state = STATE.ADD_COPY_YEAR
                self.info_text = "Write release year: "
                self.pick_text = ": "
                return
            case STATE.ADD_COPY_YEAR:
                valid, num = self.valid_num_input(command)
                if not valid:
                    return
                books = self.library.get_all_books()
                self.info_text = self.library.add_inventory(books[self.input_num], year=num)
                self.state = STATE.MAIN


if __name__ == '__main__':
    gui = Gui('db.db')
    while gui.running:
        gui.draw()
        input_str = input(gui.pick_text)
        gui.update(input_str)



