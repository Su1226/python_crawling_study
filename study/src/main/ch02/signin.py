from src.main.ch02.db import UserTable

def login(username, password):
    foundUser = UserTable.findByUsername(username)
    if foundUser is None:                   # 유저가 존재하지 않음.
        print("사용자 정보를 확인하세요.")
        return
    if foundUser.password != password:      # 비밀번호 일치가 되지 않음.
        print("사용자 정보를 확인하세요.")
        return
    print("로그인 성공!!")