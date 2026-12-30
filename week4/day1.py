def calculate_grades(score):
    if 0<=score<=100:
        if score>=98:
            grade="A"
        elif score>=75:
            grade="B"
        elif score>=60:
            grade="C"
        else:
            grade="F"
        status="Pass" if score>=60 else "Fail"
        print("Grade: ",grade)
        print("Status: ",status)
    else:
        print("Invalid Score: ")
        
        
score=int(input("Enter your score: "))
calculate_grades(score)

def http_label(status):    
    match status:        
        case 200:                 
            return "OK"        
        case 301 | 302:           
            return "Redirect"              
        case code if code >= 500: 
            return "Server error"           
        case _:                   
            return "Other"          
    def describe(point):    
            match point:        
                case (0, 0): 
                    return "origin"       
                case (0, y): 
                    return f"on y-axis at {y}"           
                case (x, 0): return f"on x-axis at {x}"        
                case (x, y): return f"point ({x}, {y})"
                
print(http_label(200))

n = 5 

def process(line):
    print("Processing:",line)
    
while n > 0: 
    print(n) 
    n -= 1 
                    
while True:                
    line = input("Enter Something: ") 
    if line == "Hello": 
        break       
     
    process(line)
    

i = 0 
items=["target", "initial" ,"end"]
while i < len(items): 
    if items[i] == "target": 
        break 
    i += 1 
else: 
    print("not found")
    
    
# If/else problems

n=int(input("Enter a number: "))
if n%15==0:
    print("FizzBuzz") 
elif n%3==0:
    print("Fizz")
elif n%5==0:
    print("Buzz")
else:
    print(n)
    
n=int(input("Enter a number: "))
if n>0:
    print("Positive")
elif n<0:
    print("Negative")
else:
    print("Zero")
    
year=int(input("ENter a year: "))
if year%400==0:
    print("Leap year")
elif year %4==0 and year%100!=0:
    print("Leap year")
else:
    print("Not a leap year")
    
a=int(input("Enter first number: "))
b=int (input("NEter second number:"))
c=int (input("Enter third number: "))
if a>=b and a>=c:
    print("Largest: ",a)
elif b>=a and b>=c : 
    print("Largest: ",b)
else:
    print("Largest: ", c)
    
    
marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid Marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
elif marks >= 40:
    print("Grade E")
else:
    print("Fail")
    
    
n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")
    
ch=input("Enter a chracter:").lower()
if len(ch)!=1 or not ch.isalpha():
    print("Enter a valid character")
elif ch in "aeiou":
    print("Vowel")
else:
    print("Consonant")
    
    
a = int(input("Enter side 1: "))
b = int(input("Enter side 2: "))
c = int(input("Enter side 3: "))

if a<=0 or b<=0 or c<=0:
    print("Invalid sides")
elif a + b > c and b + c > a and a + c > b:
    if a == b == c:
        print("Equilateral Triangle")
    elif a == b or b == c or a == c:
        print("Isosceles Triangle")
    else:
        print("Scalene Triangle")
else:
    print("Invalid Triangle")
    
x = int(input("Enter x coordinate: "))
y = int(input("Enter y coordinate: "))

if x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("Y-axis")
elif y == 0:
    print("X-axis")
elif x > 0 and y > 0:
    print("First Quadrant")
elif x < 0 and y > 0:
    print("Second Quadrant")
elif x < 0 and y < 0:
    print("Third Quadrant")
else:
    print("Fourth Quadrant")
    
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print("Result:", a + b)
elif op == "-":
    print("Result:", a - b)
elif op == "*":
    print("Result:", a * b)
elif op == "/":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")
    
    
status=int(input("Enter http status code: "))
match status:
    case 200|201|204:
        print("Success")
    case 301|302:
        print("Redirection")
    case 400|401|403|404:
        print("Client Error")
    case code if 500<=code<=599:
        print("Server Error")
    case _:
        print("Unknown status")
        
        
day=input("Enter day: ").lower()
match day:
    case "saturday"|"sunday":
        print("Weekend")
    case "monday"|"Tuesday"|"wednesday"|"thursday"|"friday":
        print("weekday")
    case _:
        print("Invalid day")
        
command={
    "action":input("Enter direction: "),
    "dir":input("Enter direction: ")
    
}
match command:
    case {"action":"move","dir":direction}:
        print("MOving",direction)
    case {"action":"stop"}:
        print("Vehicle stopped")
    case _:
        print("Invalid Command")
        
ch=input("Enter a character: ")
match ch:
    case c if len(c)!=1:
        print("Enter only one character")
    case c if c.lower() in "aeiou" and c.isalpha():
        print("Vowel")
    case c if c.isaplha():
        print("consonant")
    case c if c.isdigit():
        print("Digit")
    case _:
        print("Symbol")
        
n=int(input("Enter a number: "))
n=abs(n)
total=0
while n>0:
    digit=n%10
    total+=digit
    n//=10
    
print("Sum of digits:",total)

n=int(input("Enter a number: "))
sign=-1 if n<0 else 1
n=abs(n)
rev=0

while n>0:
    digit=n%10
    rev=rev*10+digit
    n//=10
    
print("Reverse:",sign*rev)

n=abs(int(input("Enter a number:")))
count=0
if n==0:
    count=1
while n>0:
    count+=1
    n//=10
    
print("Number of digits: ",count)

rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

indices = []

for i in range(rows):
    for j in range(cols):
        indices.append((i, j))

print("Grid indices:")

for position in indices:
    print(position)
    
start = int(input("Enter start: "))
stop = int(input("Enter stop: "))
step = int(input("Enter step: "))
offset = int(input("Enter offset: "))

if step == 0:
    print("Step cannot be zero")
else:
    total = 0

    for i in range(start, stop, step):
        total += i + offset

    print("Sum:", total)