count=0
while count<=10:
    print(count)
    count+=1
print("-"*50)

count=0
while count<=20:
    if(count%2==0):
        print(count)
    count+=1
print("-"*50)

count=10
while count>=1:
    print(count)
    count-=1
print("-"*50)

num1=int(input("enter a number :"))
while count<=10:
    print(num1,"X", count, "=",num1*count)
    count+=1
print("-"*50)

summ=0
while count<=50:
    summ=summ+count
print(summ)
print("-"*50)

summ=0
stop=True
while stop:
    num1=int(input("enter the number:"))
    if(num1==0):
        stop=False
    summ=summ+num1
print(summ)
print("-"*50)

stop=True
digit=0
num=int(input("enter the number :"))
while(num!=0):
    num=num//10
    digit=digit+1
print(digit)
print("-"*50)

# stop=True
# digit=0
# i=0
# temp=0
# num=int(input("enter the number :"))
# while(stop):
#     r=num%10
#     num=num//10
#     digit=digit+1
#     temp=r*10+temp
#     i=i+1
# print(temp)
# print("-"*50)

num = int(input("enter num:"))
r=0

while num!=0:
    di=num%10
    r=r*10+di
    num//=10
print(":",r)
print("-"*50)

passw=input("enter pass:")
stop=True
confPass=""
while(stop):
    confPass=input("enter pass to confi:")

    if(confPass!=passw):
        print("wrong pass entered .please enter the correct one")
        confPass=input("enter pass to confi:")
        if(confPass==passw):
            print("pass set finally")
            stop=False
    else:
        continue
print("-"*50)

num=int(input("enter the number :"))
fact=1
while(num!=0):
    fact=fact*num
    num=num-1
print(fact)
print("-"*50)