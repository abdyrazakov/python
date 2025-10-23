int     # целые числа
float   # числа с плавающей точкой
str     # строки
bool    # True/False

# +  -  *  /  //  %  **     # арифметика
# ==  !=  <  >  <=  >=       # сравнения
# and  or  not               # логика

print(14 * 6)
print(12 + 40)
print(4013 % 100)
print(400//20)
print(2 ** 8)


a = str(123)
b = int(134)
c = float(78.9)
d = bool(0)

print(str(int(a) + 13)  + str(b + 177))
print(d)
print(float(b) + c)

if int(a) >= b :
    print( b != b)
elif int(a) <= b:
    print(not d)

if  a == b and b == c:
    print('Impossible')
elif a != b or b == c:
    print('Possible')


for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
