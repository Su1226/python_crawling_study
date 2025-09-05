# 숫자
# 문자열 '', ""
# 논리 True, False
# list [], dictionary {}, set{}, tuple()
# 튜플은 리스트와 똑같다. (사용법도 동일함.)

name = '이수원'
age = 25
data = None
# 파이썬은 null 따위 없다. None으로 표기해야 함. -> 첫번째는 대문자.

list = [10, 20, 30, 40]
dic = {
    'name' : '이수원',
    'age' : 25,
} # 딕셔너리 키 값은 무조건 문자열로 받는다.

set = { 10, 20, 30, 40 }
tuple = (10, 20, 30, 40)
list.append(50)
# 튜플은 값을 추가할 수 없다. -> append라는 함수 자체가 없음.

print(list[2])
print(tuple[2])

# dictionary 꺼내기
nameDic1 = dic.get('name')
nameDic2 = dic['name']

# set은 순서도 key도 없다.
# 그래서 get과 관련한 함수가 없다.
# 삽입과 삭제는 가능하다.

