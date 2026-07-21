reverse=input("Enter the string where you want ot find out its a palindrome or not: ")
c=reverse.lower()
a=len(c)
b=[]
for i in range(a):
    b.append(c[a-1-i])

b="".join(b) 
print(b)  
if str(c)==str(b):
    print("THis is a palindrome")
else:
    print("Not a palindrome")