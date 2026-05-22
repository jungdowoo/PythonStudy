#Primitive data type(원시 자료형)
# 정수(Integers)
profile_number = 2030
print(profile_number)

# 소수(Floats - Decimal Point)
score = float(59) # 소수점으로 출력시킴
print(score)

# 논리형(Boolean - True or False)
is_correct = True

# 문자열(String - str)
teacher_name = "Cisca"
course_name = 'CSC'
lecture_name = """
Cisca
Oladipo
"""
print(lecture_name)

# 문자열중 문자 뽑아내기(String subscript)
print(teacher_name[len(teacher_name)-1])

# 변수 타입 알아보기(check object type)
print(type(profile_number))
print(type(teacher_name))