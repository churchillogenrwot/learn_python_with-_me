#variables (storing data)
# string (text)
name = "churchill"
# integer (whole number)
age = 24
height = 1.83

# boelean (true/false)
is_not_a_robot = True

# input and output
name = input("Enter your name: ")
print("Hello", name)

# conditions
age = 24
if age >= 24:
    print("you should marry")
else:
    print("you should wait a little bit")
    
# loops (repeating tasks/codes)
for i in range (5):
    print(i)

# while loop
count = 0
while count < 5:
    print(count)
    count += 1
    
# functions (reusable codes)
def greet(name):
    print("hello", name)
greet("churchill")

#lists (collections of data)
fruits = ["grapes", "molondo", "nanasi", "muyembe"]
print(fruits[0]) #grapes

# dictionaries(key-value data)
person = {
    "name": "churchill",
    "age": 24
}

print(person["name"])



# DAY 2 LEARING PYTHON BASICS
name = input("what is your name?:")
print("hello", name)

age = input("how old are you?: " )
print("you are ", age, "years old")

# The 4 main data types
# 1 string (text)
name = "churchill"

# 2 integer (whole number)
age = 24

# check data type
print(type(name))
print(type(age))
print(type(height))
print(type(is_not_a_robot))
c


