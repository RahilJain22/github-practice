

# question 2
#  Write a Python program to count occurrences of a substring in a string.


# string=input("enter the string: ")
# sub_string=input("enter the sub-string: ")

# if len(sub_string)>len(string) or len(sub_string)==0:
#    print("there is no occurance of sub-string in string")
#    incomplete

# question 3
#  Write a Python program to count the occurrences of each word in a given sentence.

# sentence=input("enter the sentence: ")

# for i in range(65,123):
#     a=chr(i)
#     count=0
#     for j in sentence:
#         if(a==j):
#             count=count+1
#     if(count!=0):
#         print("occurance of ",a," in sentence is",count)

# question 4
#  Write a Python program to get a single string from two given strings, separated by a space and swap the first two characters of each string.

# string1=input("enter the first string: ")
# string2=input("enter the second string: ")

# string1_list=[]
# string2_list=[]

# for i in string1:
#     string1_list.append(i)

# for i in string2:
#     string2_list.append(i)


# string1=string2_list[0]+string2_list[1]
# string2=string1_list[0]+string1_list[1]


# for i in range(len(string1_list)-2):
#     string1=string1+string1_list[i+2]
# print(string1)

# for i in range(len(string2_list)-2):
#     string2=string2+string2_list[i+2]
# print(string2)

# result=string1+" "+string2
# print(result)

# question 5
#  Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If the given string already ends with 'ing' then add 'ly' instead If the string length of the given string is less than 3, leave it unchanged 

# string=input("enter the string: ")

# if(len(string)>3):
#     if((string[-3]+string[-2]+string[-1])=="ing"):
#         string=string+"ly"
#     else:
#         string=string+"ing"
# else:
#     pass
# print(string)

# question 6
# Write a Python program to find the first appearance of the substring 'not' and 'poor' from a given string, if 'not' follows the 'poor', replace the whole 'not'...'poor' substring with 'good'. Return the resulting string

# def check(string1):
#     word=string1.split(" ")
#     not_follows_poor_count=0
    
#     for i in word:
#         if (i=="not"):
#             for j in word:
#                 if (j=="poor"):
#                     not_follows_poor_count=not_follows_poor_count+1

#     if (not_follows_poor_count!=0):
#         return "good"
#     else:
#         return string
            
# string=input("enter the string : ")
# result=check(string)
# print(result)


# question 7
# def gcd(num1,num2):
#    while num2!=0:
#      num2,num1=num1%num2,num2
#     #num1=num2
#    return num1

# num1=int(input("enter the first number:"))
# num2=int(input("enter the second number:"))
# i=1
# temp=0
# if num2==0 or num1==0 :
#     if(num1!=0):
#         gcd=num1
#         print("greatest common diviser is ",gcd)
#     else:
#         gcd=num2
#         print("greatest common diviser is ",gcd)
# else:
#    gcd1=gcd(num1,num2)
#    print(gcd1)


# qiestion 8
# Write a Python program to check whether a list contains a sublist.

# stop=True
# list=[]
# summ=0
# while(stop):
#     numm=input("enter the yes or no to add in list")
#     if(numm=="no"):
#         stop=False
#     else:
#         list1=input("enter :")
#         list.append(list1)

# stop1=True
# sublist=[]
# summ=0
# while(stop1):
#     numm=input("enter the yes or no to add in sublist")
#     if(numm=="no"):
#         stop1=False
#     else:
#         list1=input("enter :")
#         sublist.append(list1)
# numm=len(sublist)
        
# for i in sublist:
#     print(i)
#     for j in list:
#         if(i==j):
#             numm=numm-1
            

# if(numm==0):
#     print("that a list containing a sublist ")
# else:
#    print("that a list is not containing a sublist ") 

# question 9
# Write a Python program to find the second smallest number in a list.

# fh,sh,i=0,0,0
# stop=True
# list=[]

# while(stop):
#     i=i+1
    
#     if(i==5):
#         stop=False
    
#     score=int(input("Enter the Score :"))
#     list.append(score)
#     if(fh<score):
#         sh=fh
#         fh=score
        
#     else:
#         pass
    
#     if(fh>score):
#         if(sh<score):
#             sh=score
        
# print(sh)

# question 10
# Write a Python program to get unique values from a list.

# stop=True
# list=[]
# summ=0
# print("Enter the element in the to stop the enter the element just enter no .")
# print("_"*50)
# while(stop):
#     list1=input("enter the element to add in list: ")
#     if(list1=="no"):
#         stop=False
#     else:
#         list.append(list1)

# list.sort()
# print("list without unique output : ",list)
# temp=""
# un_list=[]
# for i in list:
#     if(i!=temp):
#         un_list.append(i)
#     else:
#         pass
#     temp=i
# print("list with unique output :",un_list)

# question 11
#  Write a Python program to unzip a list of tuples into individual lists.


# question 15 
#  Given a number n, write a python program to make and print the list of Fibonacci series up to n.

# n=int(input("enter the number to print the fibonacci series"))
# a,b=0,1
# list=[]

# print("First few Fibonacci numbers are ",end="")
# for i in range(n+1):
#     if(i==n):
#         print(a)
#     else:    
#         print(a,end=", ")
#     a,b=b,a+b

# question 16
#  Counting the frequencies in a list using a dictionary in Python.

# in_list=[1, 1, 1, 5, 5, 3, 1, 3, 3, 1,4, 4, 4, 2, 2, 2, 2]
# dictionary={}


# for i in in_list:
#     count=0
#     # dictionary.key(a)
#     for j in in_list:
#         if(i==j):
#             count=count+1
#             # in_list.remove(a)
#     dictionary[i]=count

# dictionary=dict(sorted(dictionary.items()))
# print(dictionary)