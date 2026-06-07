"""#positive ,neg,zero

def check (num):
    if num > 0:
        print("Positive")
    elif num < 0:
        print("Negative")
    else:
        print("Zero")
check(0)

# 2. even odd

def check(num):

    if num % 2 == 0:
        print("num ios even")
    else:
         print("num is odd")
check(10)

#3. greater form both

def check(a,b):
    if a > b:
        print("a is greator")
    else:
        print("b is a greator")
check(10,20)

#4.vote or not

def check(age):

    if age > 18:
        print("You can vote")
    else:
        print("u cannot vote")
check(17)

#5 Divisible by5 
 
def check(num):
    if num % 5 ==0:
        print("Dividbile by 5")
    else:
        print("not divisible")
check(25)

#6 leap year

def check(year):
    if year % 4 == 0:
        print("leap Year")
    else:
        print("not leap")
check(2008)

#7 character or vowel

def check(ch):
    if ch in "aeiouAEIOU":
        print("vowel")
    else:
        print("character")
check("s")


      
    #8 largesh among 3 numbers
def check(a,b,c):
    if a > b and a > c:
        print("a is larger")
    elif b > a and b > c:
        print("b is greator")
    else:
        print("C is greator")
check(10,20,30)

#9 sum of 1 t 100

def sum():
    s = 0

    for i in range(1, 101):
        s = s + i

    print(s)

sum()

#10 multiplication table

def table(n):
    for i in range (1,11):
        print(n * i)
table(10)

#11square of number

def square(n):
    print(n * n)
square(10)

#12 factorial ising loops

def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    print(fact)

factorial(5)

#13 prime nums
def prime(num):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == 2:
        print("Prime num")
    else:
        print("Not Prime num")

prime(7)

#14 sum of digits
def sum(n):
    s = 0

    while n > 0:
        s = s + n % 10
        n = n // 10

    print(s)

sum(18)

#15 accept number from 1 to n
def sum(n):
    s = 0

    for i in range(1, n + 1):
        s = s + i

    print(s)

sum(10)

# lists codrs

#16 create a lost
l = [1,2,3,4,5,6,7,8,9,10]

for i in l:
    print(i)

#17 largest in list

l = [10,20,30,40,50,60,70]
print(max(l))

#18 small in list

l = [10,20,30,40,50,60]
print(min(l))

#19sum of listo
l = [10,20,30,40,50]
print(sum(l))

#20 average
l = [16,17,18,19,20]
print(sum(l)/len(l))

#21even prsnt

l = [10,11,12,13,14]

count = 0

for i in l:
    if i % 2 == 0:
        count += 1

print(count)

#22 odd
l = [10,11,12,13,14,15]

odd = []

for i in l:
    if i % 2 != 0:
        odd.append(i)

print(odd)


#23elemenr in in list or not

l = [16,17,18,19,20]

if 18 in l:
    print("Found")
else:
    print("Not Found")

#24 reverse
# 24. Reverse a list
l = [16,17,18,19,20]
print(l[::-1])

#25second large element
l = [10, 20, 30, 40, 50]

l.sort()

print(l[-2])

#dict codes

#26create the dictionary

student = {"name": "Sarth","age": 18,"city": "Pune"}
print(student)

#27 keys in listo

student = {"name": "Sarth","age": 18,"city": "Pune"}
print(student.keys())

#28vlaues
student = {"name": "Sarth","age": 18,"city": "Pune"}
print(student.values())

#29add new
student = {"name":"Sarth","age":18}
student["city"] = "pakisthan"
print(student)

#30 update list
student = {"name":"Sarth","age":18}
student["age"] = 19
print(student)

#31 key is teir or not
student = {"name":"Sarth","age":18}
student["age"] = 19
print(student)

#32del key
student = {"name":"Sarth","age":18,"city":"Pune"}
student.pop("city")
print(student)

#33total
student = {"name":"Sarth","age":18,"city":"Pune"}
print(len(student))"""

#34count key and values

student = {"name":"Sarth","age":18,"city":"Pune"}
for keys,value in student.items():
    print(keys,value)