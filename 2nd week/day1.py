num=2_500_000
print(num)
num=0b1111
print(num)
print(bin(num))

num=200
print("Binary:",bin(num))
print("Octal:",oct(num))
print("Hexadecimal:",hex(num))
print(round(4.5))
print(round(5.5))

num=3.14159
print("Rounded to 3 decimal places: ",round(num,3))

num=2500
print(round(num,-3))

a=0.1+0.2
print(a)
print(a==0.3)

b=0.3
print(abs(a-b)<1e-9)

result=divmod(29,4)
print("divmod(29,4)= ",result)

numbers=[4,9,1,7]
print("Max:",max(numbers))
print("Min:",min(numbers))

a=-8
b=5
difference=abs(a-b)
print("Difference between",a,"and",b,"is",difference)

total=sum(range(1,101))
print("Sum of first 100 natural numbers:",total)

num=9.99
print(int(num))

num=-9.99
print(int(num))

s="17"
print(int(s))
print(type(int(s)))

#s="17.0"
#print(int(s))

s="17.0"
print(int(float(s)))
print(type(int(float(s))))

print(int(True))
print(int(False))

num=int("101",2)
print(num)

num=int("FF",16)
print(num)

num=7
a=float(num)
b=str(num)
print(a,type(a))
print(b,type(b))

numbers=[1,2,3]
s=str(numbers)
print(s,type(s))

print(bool(' '))
print(bool(''))
print(bool('0'))
print(bool([]))

try:
    num=int(input("Enter a number: "))
    print("You entered:",num)
except ValueError:
    print("Invalid input. Please enter a valid integer.")
    
a=int(-7.9)
b=-7.9//1
print(a,b)

num=3.9999999
print(int(num))
print(round(num))
print("Hello")