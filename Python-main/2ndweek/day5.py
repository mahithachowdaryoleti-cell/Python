print(17//5 , 17%5)
x=20
x+=10
x//=5
print(x)
a=10
b=20
if a>b:
    print("a is greater than b")
else:
    print("b is greater than a")
n=10
if n%2==0:
    print("n is even")  
else:
    print("n is odd")

if n>0:
    print("n is positive")
elif n<0:
    print("n is negative")
else:
    print("n is zero")

if not (n>0):
    print("n is not positive")

print(2**8)

print(7==7.0)
print(5!=5)
if 1<=n and n<=100:
    print("The number is in between 1 and 100 ")

if 1<=n<=100:
    print("in between 1 and 100")

if not (5>3):
    print("false")

print(0 and 5)
print(3 and 5)
print('' or 'default')
print('hi' or 'x')
username=""
name=username or "Guest"
print(name)
print(not(5>3))

username=True
password=True
account_active=True
if username and password and account_active:
    print("Login Successful")
else:
    print("Login failed")

