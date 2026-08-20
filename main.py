from utils.helpers import *
from models import specialized_books as s

book_infos = {}
isbn_infos = set()

while True:
    print("안녕하세요 도서 관리 시스템입니다. \r\n사용하실 메뉴의 번호를 입력 후 엔터를 눌러주세요.")
    print("1. 도서 등록\r\n"
    "2. 전체 도서 조회\r\n"
    "3. 도서 검색\r\n"
    "4. 대여/반납 처리\r\n"
    "5. 종료\r\n")

    input_num = get_valid_input("메뉴 번호 : ", "올바른 메뉴 번호를 입력해주세요.", is_valid_menu)
    input_num = int(input_num)
    
    if input_num == 1:
        print("="*30)
        print("도서 등록")
        title = get_valid_input("도서명 : ", "올바른 도서명을 입력해주세요", is_valid_str)
        author = get_valid_input("저자 : ", "올바른 저자를 입력해주세요", is_valid_str)

        while(True):
            isbn = get_valid_input("ISBN : ", "올바른 ISBN을 입력해주세요", is_valid_int)
            if isbn in isbn_infos:
                print("중복된 ISBN 입니다.")
                continue
            else:
                break


        category = get_valid_input("카테고리(P - 종이책, E - 전자책) : ", "올바른 분류를 입력해주세요", lambda x : x == "P" or x == "E")

        if category == "P":                 
           
            pages = get_valid_input("페이지수 : ", "올바른 페이지수를 입력해주세요", is_valid_int)
            book_infos[isbn] = s.PaperBook(title, author, isbn, category, int(pages))
        else:

            size = get_valid_input("파일 사이즈(MB) : ", "올바른 파일 사이즈를 입력해주세요.", is_valid_int)
            book_infos[isbn] = s.EBook(title, author, isbn, category, int(size))
        
        isbn_infos.add(isbn)

        print("도서가 등록되었습니다.")
        print("="*30)

        continue
    elif input_num == 2:
        print("="*30)
        print("전체 도서 조회")

        if len(book_infos) <= 0:
            print("등록된 도서가 없습니다.")
            print("="*30)
            continue

        for book in book_infos.values():
            print(book)

        print("="*30)
    elif input_num == 3:
        print("="*30)
        print("도서 검색")
        print("검색할 도서의 ISBN을 입력해주세요.")
        search_isbn = get_valid_input("ISBN : ", "올바른 ISBN을 입력해주세요", is_valid_int)

        if search_isbn in isbn_infos:
            print(book_infos[search_isbn])
        else:
            print("존재하지 않는 ISBN 입니다.")
        print("="*30)

        continue
    elif input_num == 4:
        print("="*30)
        print("도서 대여/반납")

        print("대여/반납할 도서의 ISBN을 입력해주세요.")

        input_isbn = get_valid_input("ISBN : ", "올바른 숫자를 입력해주세요", is_valid_int)
        if input_isbn not in isbn_infos:
            print("등록되지 않은 ISBN 입니다.")
            print("="*30)
            continue

        if book_infos[input_isbn].get_is_rented():
            book_infos[input_isbn].set_is_rented(False)
            print("반납되었습니다.")
        else:
            book_infos[input_isbn].set_is_rented(True)
            print("대여되었습니다.")
                
        print("="*30)
        continue
    elif input_num == 5:
        
        print("종료되었습니다.")
        break
                   

         

          
        