from src.main.ch02.signin import login
from src.main.ch02.signup import signup

if __name__ == '__main__':
    while True:
        print("[ 메뉴 선택 ]")
        print("1. 회원가입")
        print("q. 프로그램 종료")

        seletedNumber = input("번호를 입력하세요 >> ")

        if seletedNumber == "q":
            break
        elif seletedNumber == "1":
            username = input("사용자 이름 : ")
            password = input("비밀번호 : ")
            email = input("이메일 : ")
            signup(username, password, email)
        elif seletedNumber == "2":
            username = input("사용자 이름 : ")
            password = input("비밀번호 : ")
            login(username, password)
        else:
            print("다시 입력하세요. ")
    pass