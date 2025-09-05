class User:
    def __init__(self, username, password, email):  # 객체를 생성하는 생성자
        self.username = username                    # self는 java에서의 this와 같다. (class 내에서 자기 자신을 가리킴.)
        self.password = password                    # 멤버 변수는 다음과 같이 self.변수명 = 변수명으로 써야 된다. (정의가 됨.)
        self.email = email

    def __str__(self):
        return f'{self.username} {self.password} {self.email}'
        # 'f'는 표현식으로, format을 의미함. -> f formatting

# 접근 지정자가 있긴 하지만, 사용하지 않음.
# private를 하지 않기 위해서 사용됨.
# user1 = User('test1', '1234', 'test@gmail.com') # 객체 생성
# print(user1) # 주소가 나옴. -> str로 인해 내부의 정보를 가져온다.