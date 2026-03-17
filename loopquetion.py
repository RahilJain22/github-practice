# list=[12,5,18,7,20,3,15]
# summ=0
# countless=0
# for i in list:
#     summ=summ+i
#     if(i>10):
#         print(i)
#     if(i<10):
#         countless=countless+1
# print("total summ of all num",summ)
# print(countless,"numbrs are less than 10 in list")

# q2
# stop=True
# list=[]
# summ=0
# while(stop):
#     numm=int(input("enter the num"))
#     if(numm==0):
#         continue
#     elif(numm==-1):
#         stop=False
#     else:
#         list.append(numm)
#         summ=summ+numm
# print("total summ",summ)
# print("number of valid enter:")
# print(list)

# q3
string="Python makes data science powerful and simple"
word=string.split(" ")
count=0
for i in word:
    if(len(i)>5):
        print(i)
    if(i[0]=="p"):
        count=count+1
print(count,"num of words starts with letter p")


# q4
# list=[4,7,2,9,6,3,8]
# count=0
# for i in list:
#     if(i%2==0):
#         print(i)
#     else:
#         count=count+1
#     if(i>8):
#         break
# print(count,"num are odd in list ")

# q5
# i=11
# while(i>0):
#     i=i-1
#     if(i==5):
#         continue
#     elif(i==2):
#         break
#     else:
#         print(i)
    
