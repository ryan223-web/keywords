import keyword
print(keyword.kwlist) 

a=input ("Enter a value: ")
for i in a:
    if i == 'A':
        print("A is found")
        break
    else: 
     print("A is not found")





for x in range(10):
    if x% 20 == 0:
        print("twist")
    elif x% 15 == 0:
        pass
    
    elif x% 5== 0:
        print("fizz")
    elif x% 3 == 0:
        print("buzz")
    else:        
        print(x)





a = 10
while a > 0:
    a = a - 1
    if a ==5:
        continue
    print('\ncurrent value of a is:',a)

def sum(a,b):
    return a+b
res = sum(12,30)

print(res)