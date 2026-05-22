# 입력창을 이용해 변수 name에 저장
name = input("What is your name?")

# 변수에 저장된 값을 출력
print("Here is my name, " + name)

# 프로그램은 혼자 만드는 것이 아니기에 또한 자신이 나중에 읽을 수 있어야 하기에 의미가 있는 이름을 붙여주는 것이 중요합니다.
name = "joon"
print(name)

# 변수 여러개 한꺼번에 지정
x, y = 1, 2
print(x)
print(y)

# 변수 순차적으로 지정(오른쪽 변수부터 저장 후, 왼쪽 변수가 저장)
x = y = 1
print(x)
print(y)

# 정수끼리 +를 이용해 더하면, 정수의 합
# int + int => int
print(1 + 2)

# 정수와 소수점을 더하면, 소수점
# int + float => float
print(1 + 1.5)

# 문자열과 문자열을 더하면, 또 다른 문자열
# str + str => str
print("Hello" + " World")