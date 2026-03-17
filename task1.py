# # PYTHON MASTER PRACTICE SET  
# ## Covers Sessions 1 to 7  
# Easy → Moderate → Difficult

# ------------------------------------------------------------
# EASY LEVEL
# ------------------------------------------------------------

# 1. Print the message: "Python Practice Session".
print("python practice session")

# 2. Create a variable called age and store your age.
#    Print its datatype.
age = 21
print(type(age))

# 3. Take user input for marks and convert it into float.
marks = int(input("Enter your marks:- "))
float_marks = float(marks)
print(type(float_marks))

# 4. Convert the string "data science" into uppercase.
sub = "data science"
print(sub .upper())

# 5. From the string "MachineLearning", print the last character.
name = "machinLearning"
print(name[-1])

# 6. Create a list [10, 20, 30, 40].
#    Print the second element.
list_numbers =[10,20,30,40]
print(list_numbers[1])

# 7. Add 50 to the end of the above list.
list_numbers .append(50)
print(list_numbers)

# 8. Create a tuple (1, 2, 3, 4).
#    Print the length of the tuple.
tuple_numbers = (1, 2, 3, 4)
print(len(tuple_numbers))

# 9. Create a set with duplicate values: {1,2,2,3,3,4}.
#    Print the set.
set_numbers = {1,2,2,3,3,4}
print(set_numbers)

# 10. Create a dictionary with:
#     "Pen": 10
#     "Notebook": 50
#     Print the price of "Pen".

items = {"pen" : 10,
         "notebook" : 50}
print(items.values())

# ------------------------------------------------------------
# MODERATE LEVEL
# ------------------------------------------------------------

# 11. Take input for product price as string.
#     Convert it to float.
#     Add 18% GST and print final price.
price = (input("Enter product price "))
print(price)
price_float = float(price)
print(type(price_float))
price_gst = (price_float*0.18)
final_price = (price_float + price_gst)
print ("final price with GST:-", final_price)

# 12. Given the list:
#     marks = [85, 90, 85, 92, 90]
#     Remove duplicates and sort the result.
marks = [85, 90, 85, 92, 90]
marks_set = set(marks)
print(marks_set)

# 13. From the string:
#     " HP-Laptop "
#     Perform:
#     - Remove extra spaces
#     - Convert to lowercase
#     - Replace "-" with space
name = "Hp-Laptop"
print(name .strip() .lower() .replace("-", " "))

# 14. Create a dictionary:
#     {
#       "Laptop": 50000,
#       "Mobile": 20000
#     }
#     - Add "Tablet": 15000
#     - Update Mobile price to 22000
#     - Delete Laptop
product = {
      "Laptop": 50000,
      "Mobile": 20000
    }
product ["Tablet"] = 15000
print(product)
product ["Mobile"] = 22000
print(product)
del product ["Laptop"]
print(product)

# 15. Create two sets:
#     A = {1,2,3,4}
#     B = {3,4,5,6}
#     Find:
#     - Union
#     - Intersection
#     - Difference A - B
a = {1,2,3,4}
b = {3,4,5,6}
print("union of a & b:-", a.union (b))
print("intersection of a & b:-",  a. intersection (b))
print("diff between a & b:-", a. difference (b) )

# 16. Take revenue and target as input.
#     If revenue > target print "Achieved"
#     Else print "Not Achieved"
revenue = (int(input("enter yearly revenue:- ")))
target = (int(input("enter yearly target:- ")))
if revenue > target:
    print("Archived")
else:
    print("Not Archived")

# 17. Take marks as input.
#     If marks >= 90 print "Excellent"
#     elif marks >= 75 print "Good"
#     else print "Needs Improvement"
std_marks = (int(input("Enter your marks:- ")))
if std_marks >= 90:
    print("Excellent")
elif std_marks >= 75:
    print("Good")
else:
    print("Needs improvement")


# ------------------------------------------------------------
# DIFFICULT LEVEL
# ------------------------------------------------------------

# 18. Given a list of numbers:
#     [10, 20, 30, 40, 50]
#     - Convert it to tuple
#     - Convert tuple to set
#     - Convert set back to list
#     Print each step.
num1 = [10, 20, 30, 40, 50]
num1_tuple = tuple (num1)
print(num1_tuple)
print(type(num1_tuple))
num1_set = set (num1_tuple)
print(num1_set)
print(type(num1_set))
num1_list = list(num1_set)
print(num1_list)
print(type(num1_list))

# 19. Given:
#     products = {
#       "Pen": 10,
#,       "Notebook": 50,
#       "Pencil": 5
#     }

#     Calculate total price of all products.
#     If total > 60 print "High Inventory Value"
#     Else print "Normal Inventory Value"
prod = {"pen" : 10,
        "notebook" : 50,
        "pencil" : 5}
print(prod .values())
sum_prod_price = sum(prod .values())
print(sum_prod_price)
if sum_prod_price > 60:
    print("high inventory value")
else:
    print("Normal inventory value")


# 20. Take a sentence as input.
#     - Convert to lowercase
#     - Split into words
#     - Convert words into set
#     Print unique words only.
sentence = (input("write a sentence:- "))
print(sentence .lower())
print(sentence .split())
sentence_set = set(sentence)
print(sentence_set)

# 21. Create a nested condition:
#     revenue = 120000
#     target = 100000
#     region = "North"

#     If revenue > target:
#         If region == "North":
#             Print "North Region Achieved"
#         Else:
#             Print "Other Region Achieved"
#     Else:
#         Print "Target Not Achieved"
rev = (int(input("Enter revenue:- ")))
tgt = (int(input("enter target:- ")))
reg = (input("enter region:-"))

if rev > tgt:
    if reg == "north":
        print("north region archived")
    elif reg == "south":
        print("south region archived")
    else:
        print("other region archived")
else:
    print("target not archived")


# 22. Given a tuple:
#     (10, 20, 30, 20, 40, 20)

#     - Count how many times 20 appears.
#     - Find index of 30.
n_tuple = (10, 20, 30, 20, 40, 20)
print("counting of 20:- " , n_tuple .count(20))

# 23. Create a list of 5 numbers from user input.
#     Print:
#     - Maximum
#     - Minimum
#     - Average
n_list =[]
n_list .append(int(input("enter 1st number:- ")))
n_list .append(int(input("enter 2nd number:- ")))
n_list .append(int(input("enter 3rd number:- ")))
n_list .append(int(input("enter 4th number:- ")))
n_list .append(int(input("enter 5th number:- ")))

print("maximum number in list:- ", max(n_list))
print("minimum number in list:- ", min(n_list))
print("total of list:- ", sum(n_list))
print("length of list:- ", len(n_list))
print("average:- ", sum(n_list)/ len(n_list))

# 24. Given:
#     data = ["Apple", "apple", "APPLE", "Banana"]
#     Convert all elements to lowercase.
#     Remove duplicates.
#     Print final cleaned list.
data = ["Apple", "apple", "APPLE", "Banana"]
lower_data = [items .lower() for items in data  ]
print(lower_data)
set_data = set(lower_data)
print(set_data)
list_data = list(set_data)
print(list_data)

# 25. Create a dictionary where:
#     key = product name
#     value = quantity
#     If quantity > 100 print "High Stock"
#     Else print "Low Stock"

stock = {"mouse": 96,
         "keyboard":110,
         "pendrive":950,
          "monitor":55 }
print(stock.keys)
print(stock.values())
for stock, quantity in stock.items ():

    if quantity > 100:
        print(stock, "- high stock")
    else:
        print(stock, "- low stock")