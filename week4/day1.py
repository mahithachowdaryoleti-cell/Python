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
items=(target)
while i < len(items): 
    if items[i] == target: 
        break 
    i += 1 
else: 
    print("not found")
