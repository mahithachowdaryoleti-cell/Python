
fruits=["apple","banana","cherry"]
print("Fruits:", fruits)
print(fruits[0])


coordinates = (4, 5)
print("Coordinates:", coordinates)
try:
    coordinates[0] = 10
except TypeError as e:
    print("A tuple cannot be changed:", e)
    

colors = {"red", "green", "blue", "red"}
print("set:", colors)
print("Number of unique colors:",len(colors))


person={"name": "John", "age": 30, "city": "New York"}
print("Name:", person["name"])
print("Age:", person["age"])
print("City:", person["city"])




empty_braces={}
empty_set=set()
print("{} creates", empty_braces)
print("set() creates", empty_set)


values=[[1,2,3],(4,5,6),{7,8,9},{"a": 10, "b": 20}]
for value in values:
    print("Type:", type(value), "Value:", value)
    

value=42
print("value:",value)
print("Is it an integer?",type(value)==int)


v=42
print("Is value an int:?", isinstance(v,int))
print("Is value a string:?", isinstance(v,str))


values=(42,3.14,"hello")
for value in values:
    print(repr(value),"is int or float?", isinstance(value,(int,float)))
    
    
student={"name":"Asha","age":20}
student["grade"]="A"
print("Student:", student)


number_text=42
number=int(number_text)
print(number,type(number))

num=100
text_value=str(num)
print(text_value,type(text_value))

value=3.9
result=int(value)
print("int(3.9)= ",result)
print("int() truncates the decimal part: it does not round to the nearest integer.")

n=7
result=float(n)
print("float(7)= ",result)

values=[0,"","0",1]
for value in values:
    print(f"bool({repr(value)})= {bool(value)}")
    
characters=list("abc")
print(characters)

numbers=[1,2,3,4]
print("Original list:", numbers)
print("Tuple: ", tuple(numbers))
print("Set:", set(numbers))

text_value="3.5"
try:
    print(int(text_value))
except ValueError as e:
    print("int('3.5) fails because it is not a whole-number string:", e)
    
fixed_value=int(float(text_value))
print("conver through float first: ",fixed_value)


result=5+2.0
print("5+2.0= ",result)
print("Type of result:", type(result))

result=True+1
print("True+1= ",result)
print("bool is a subclass of int, so True is treated as 1 and False as 0.")

try:
    result="5"+3
    print(result)
except TypeError as e:
    print("Cannot add string and integer:", e)
    print("Python Error:", e)
    
result=int("5")+3
print("int('5')+3= ",result)

result="5"+str(3)
print("'5'+str(3)= ",result)

name=input("Enter your name: ")
print("Hello,", name, "Welcome")

age=int(input("Enter your age: "))
print("Next year, you will be", age+1, "years old.")

first=float(input("Enter first number: "))
second=float(input("Enter second number: "))
print("Sum:", first+second)

value=3.9
print("round(3.9)= ",round(value))
print("int(3.9)= ",int(value))
print("round() rounds to the nearest integer, while int() truncates the decimal part.")

numbers={5,2,4,2,1,5,6,0}
sorted_numbers=sorted(numbers)
print("Original set:", numbers)
print("Sorted list:", sorted_numbers)

division_result=4/2
conversion_result=int(division_result)
print("4/2= ",division_result, "| type:", type(division_result))
print("int(4/2)= ",conversion_result, "| type:", type(conversion_result))

age_years=int(input("Enter your age in years: "))
age_months=age_years*12
print("Your age in months is:", age_months)
