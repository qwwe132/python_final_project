class Book():
    def __init__(self, title, author, isbn, category):
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__category = category
        self.__is_rented = False

    def __str__(self):
        return f"[{self.__title}]\r\n저자 : {self.__author} \r\nISBN : {self.__isbn}\r\n상태 : {self.get_rent_status()}"

    def get_title(self):
        return self.__title

    def set_title(self, title):
        self.__title = title

    def get_author(self):
        return self.__author

    def set_author(self, author):
        self.__author = author

    def get_isbn(self):
        return self.__isbn

    def set_isbn(self, isbn):
        self.__isbn = isbn

    def get_is_rented(self):
        return self.__is_rented

    def set_is_rented(self, isRent):

        if type(isRent) == bool:
            self.__is_rented = isRent
        else :
            print("올바른 타입이 아닙니다.")

    def get_rent_status(self):
        if self.__is_rented == True :
            return "대여중"
        else :
            return "미대여"
        
    def get_category(self):
        return self.__category
        
    def set_category(self, category):
        self.__category = category
        print(f"{self.get_title()}의 분류가 {self.__category}로 설정되었습니다.")