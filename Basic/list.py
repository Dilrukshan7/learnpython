fruits = []
fruits.append("apple")
print(fruits) # print the list of fruits
print(fruits[0])# print the first fruit in the list
fruits.append("banana")
fruits.append("Orange")
txt = ""
for i in fruits:
    print(i)
for i in fruits:
    txt += i + ","
print(txt) # print the list of fruits as a string separated by commas