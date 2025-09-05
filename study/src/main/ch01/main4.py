for i in range(15):
    if i == 0:
        print('*', end='\n')
    if i > 0 and i <3:
        print('*', end='')
    if i == 2:
        print('')

print()

for i in range(5):
    for j in range(i + 1):
        print('*', end='')
    print('')


print()

for i in range(5):
    print('*' * (i + 1))

# 파이썬에서 {}는 dictionary와 set만 가능함.
# 파이썬에서는 들여쓰기를 이용한다. -> : 를 쓰는 순간 들여쓰기가 된다.

while True:
    str = input("입력하세요 : ")
    if str == 'q':
        break
    elif str == '1':
        print("1번 메뉴입니다.")
    else :
        print("다시 입력하세요.")