def p01_solid_square(n=5):    
    for i in range(n):        
        for j in range(n):            
            print("*", end=" ")        
        print()
        
p01_solid_square(5)

def p02_hollow_square(n=5):    
    for i in range(n):        
        for j in range(n):            
            if i == 0 or i == n-1 or j == 0 or j == n-1:                
                print("*", end=" ")            
            else:                
                print(" ", end=" ")        
        print()
        
p02_hollow_square(5)

print("Hello")