for i in range(1,5):
    print(i)
print("-"*30)

for i in range(21):
    if(i%2==0):
        print(i)
print("-"*30)

l=[1,2,3,4,5]
for i in range(len(l)):
    print(l[i])
print("-"*30)

summ=0
for i in range(11):
    summ=summ+i
print(summ)
print("-"*30)

for i in range(1,11):
    print("7X", i, "=",7*i)
print("-"*30)

l=[2,5,8,11,14]
countt=0
for i in range(len(l)):
    if(l[i]>6):
        countt=countt+1
print(countt)
print("-"*30)

s="PYTHON"
for i in range(len(s)):
    print(i+1,"=",s[i])
print("-"*30)

for i in range(10,0,-1):
    print(i)
print("-"*30)

ln=0
l=[3,9,1,6,4]
for i in range(len(l)):
    if(ln<l[i]):
        ln=l[i]
print("largest number in list ",ln)
print("-"*30)

for i in range(1,11):
    print(i*i)
