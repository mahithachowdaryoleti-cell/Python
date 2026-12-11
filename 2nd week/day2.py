s="Consistency"
print(s[0])
print(s[-1])

s="Programming"
print(s[4])

s="Consistency"
print(s[:4])

print(s[-3:])

print(s[:-2])
print(s[2:8])
print(s[::2])
s="Python"
print(s[::-1])

if s==s[::-1]:
    print(s,"is a palindrome")  
else:
    print(s,"is not a palindrome")
    
s="Python"
print(s[0:100])

s="ABCDEFG"
print(s[2:5])

s="user@email.com"
domain=s[s.find('@')+1:]
print("Domain:",domain)

s="abcdefghij"
print(s[::3])

result=s[:5][::-1]+s[5:]
print("Result:",result)

s="report.pdf"
extension=s[s.rfind('.')+1:]
print("Extension:",extension)

s="Programming"
print(s[-6:-2])

s="Python"
mid=len(s)//2
first_half=s[:mid]
second_half=s[mid:]
print("First half:",first_half)
print("Second half:",second_half)

s="Hello"
print(s[100:200])

s="python"
print(s[::-2])

print(s[1:-1])
