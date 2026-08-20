from .base_book import Book

class PaperBook(Book):
    def __init__(self, title, author, isbn, category, pages):
        super().__init__(title, author, isbn, category)
        self.__pages = pages

    def __str__(self):
        return super().__str__() + f"\r\n페이지수 : {self.__pages}"

    def get_pages(self):
        return self.__pages

    def set_pages(self, pages):
        if type(pages) == int or type(pages) == float:
            self.pages = pages
        else:
            print("숫자만 입력해주세요.")



class EBook(Book):
    def __init__(self, title, author, isbn, category, size):
        super().__init__(title, author, isbn, category)
        self.__size = size

    def __str__(self):
        return super().__str__() + f"\r\n사이즈 : {self.__size}"

    def get_size(self):
        return self.__size

    def set_size(self, size):
        if type(size) == int or type(size) == float:
            self.__size = size
        else:
            print("숫자만 입력해주세요.")