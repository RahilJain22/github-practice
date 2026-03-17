# # # ent=int(input("enter age : "))
# # # # name= ent+"\n"
# # # # print(name*5)
# # # print(ent*5)
# # # print(input("enter aything :"))
# # # print(type(ent))
# # # var=str(ent)
# # # print(type(var))

# # # int – whole numbers (e.g., 10, -5)

# # # float – decimal numbers (e.g., 3.14)

# # # str – text or strings (e.g., "Hello")

# # # bool – logical values (True, False)

# # # list – ordered, changeable collection (e.g., [1, 2, 3])

# # # tuple – ordered, unchangeable collection (e.g., (1, 2, 3))

# # # dict – key-value pairs (e.g., {"name": "Alice", "age": 20})

# # # check a variable’s data type using: type(age)

# # a=["list","holla","fhi","adfef"]
# # e=[]
# # o=[]

# # for i in range(len(a)):
# #     if(i%2==0):
# #         e.append(a[i])
# #     else:
# #         o.append(a[i])
# # print(e)
# # print(o)

# # a.insert(1,"hrh")
# # a.pop()
# # a.pop(2)

# # print(a)


# # product={"laptop":50000,"tv":100000}
# # product["mobile"]=70000
# # product["tv"]=2500000
# # print(product)
# # del product["laptop"]
# # print(product)

# n=int(input("enter income : "))
# region="south"
# if n<=250000 and region=="south":
#     print("no Tax")
# elif(n>0):
#     print("positive")
# else:
#     print("zero")

# while():
#     r=num

# print("hii"*20)

# n=5
# while(n>0):
#     print(n)
#     n=n-1

# def fact(n):
    
#     if(n==1):
#         return 13
    
#     return  n*fact(n-1)

# print(fact(5))


a=10
b=9
v=int(input("enter value :"))
g=int(input("enter value :"))
result=v/g
print(result)

if v<g:
    raise ValueError("v should be greater than g ")