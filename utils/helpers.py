
# 올바른 메뉴번호인지 확인
def is_valid_menu(num):

    try:
        num = int(num)
    except ValueError as e:
        return False

    if num > 0 and num <= 5:
        return True
    else:
        return False

# 올바른 문자를 입력했는지 확인
def is_valid_str(input_str):
    if type(input_str) == str and input_str != "":
        return True
    else:
        return False

# 올바른 숫자를 입력했는지 확인
def is_valid_int(input_num):

    try:
        input_num = int(input_num)
    except ValueError as e:
        return False

    if input_num > 0:
        return True
    else:
        return False

def get_valid_input(info_str, warning_str, func):
    while True:
        if info_str:
            print(info_str, end="")

        input_value = input()

        is_valid = True
        
        if not func(input_value):
            is_valid = False

        if not is_valid:
            print(warning_str)
        else:
            break

    return input_value
    
    

    

