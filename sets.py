#Sets in python
#1. Create a set named my_set containing an integer, a float,
#a string, and a Boolean value.
#Print the set and check its type using type().
'''
my_set={10,45.65,"Mandar",True}
print(type(my_set))
'''
#2. Create a set named colours
#containing red, blue, green, red, and blue. Print it
#and observe how duplicate values are handled.
'''
colours={"red","blue","green","red","blue"}
print(colours)
'''
#3. Create an empty list, tuple, dictionary, and set.
#Print the type of each variable.
#Use the correct syntax to create an empty set.
'''
list=[]
print(type(list))
tup=()
print(type(tup))
dic={}
print(type(dic))
my_set=set()
print(type(my_set))
'''
#4. Create a list containing 10, 20, 30, 40, 50, and 60.
#Convert it into a set and print both variables.
'''
list_1=[10,20,30,40,50,60]
set_1=set(list_1)
print(set_1)
'''
#5. Create a set of at least 5 student names.
#Try to access an element using indexing. Observe the result
#and explain why set indexing is not supported.
'''
students={"rakesh","mohan","sushant","aniket","vinayak"}
print(students[0])
'''
#6. Create a list containing repeated numbers.
#Convert it into a set to remove duplicate values, then print the result
'''
numbers = [10, 20, 30, 10, 20, 40, 50, 30]

unique_numbers = set(numbers)
print(unique_numbers)
'''
#7. Create a set named students containing Aarya, Prisha, Trisha, and Anavi. Add Adhyayan using add().
'''
students = {"Aarya", "Prisha", "Trisha", "Anavi"}

students.add("Adhyayan")

print(students)
'''
#8. Create a set of 3 programming languages. Add multiple languages at once using update().
'''
languages = {"Python", "Java", "C"}
languages.update(["C++", "JavaScript", "PHP"])
print(languages)
'''
#9. Create a set of 5 city names. Remove Pune using remove()
'''
cities = {"Pune", "Mumbai", "Delhi", "Nagpur", "Nashik"}
cities.remove("Pune")
print(cities)
'''
#10. Create a set of employee names. Use discard() to remove a present name, then try discarding a name that is not present. Observe the result.
'''

employees = {"Mandar", "Rahul", "Amit", "Priya", "Sneha"}
employees.discard("Rahul")
print(employees)
employees.discard("Rohan")
print(employees)
'''
#11. Create a set of 5 numbers and use pop() to remove one element. Print the set before and after.
#(The removed value may be unpredictable.)
'''

numbers = {10, 20, 30, 40, 50}

print("Before pop:", numbers)

removed_value = numbers.pop()

print("Removed value:", removed_value)

print("After pop:", numbers)
'''
#12. Create a set containing 5 fruits. Use clear() to remove all elements and print the set.
'''

fruits = {"Apple", "Banana", "Mango", "Orange", "Grapes"}
print("Before clear:", fruits)
fruits.clear()
print("After clear:", fruits)
'''
#13. Create a set of 5 subjects. Add one subject using add(), add three subjects using update(), then remove one using discard(). Print the final set.
'''

subjects = {"Python", "Java", "HTML", "CSS", "JavaScript"}
subjects.add("SQL")
subjects.update(["C", "C++", "PHP"])
subjects.discard("HTML")
print(subjects)
'''
#14. Create A = {10, 20, 30, 40, 50} and B = {40, 50, 60, 70, 80}.

#Find their union using the | operator.
'''
A = {10, 20, 30, 40, 50}
B = {40, 50, 60, 70, 80}

result = A | B

print("Union of A and B:", result)
'''
#15. Using sets A and B, find the elements present in A but not in B using the - operator.
'''

A = {10, 20, 30, 40, 50}
B = {40, 50, 60, 70, 80}

result = A - B

print("Difference of A and B:", result)


'''
#16. Using sets A and B, find the elements present in B but not in A.
'''
A = {10, 20, 30, 40, 50}
B = {40, 50, 60, 70, 80}

result = B - A

print("Elements present in B but not in A:", result)
'''
#17. Create two sets of student roll numbers. Use the & operator to find roll numbers common to both sets.
'''
A = {101, 102, 103, 104, 105}
B = {103, 104, 105, 106, 107}

result = A & B

print("Common roll numbers:", result)
'''
#18. Create two sets of sports played by students in Class A and Class B. Display all unique sports using union and common sports using intersection.
'''

class_A = {"Cricket", "Football", "Hockey", "Badminton"}
class_B = {"Football", "Tennis", "Cricket", "Basketball"}

unique_sports = class_A.union(class_B)

common_sports = class_A.intersection(class_B)

print("All unique sports:", unique_sports)
print("Common sports:", common_sports)
'''
#19. Create {12, 45, 23, 67, 34, 89}. Find the maximum and minimum values using max() and min().
'''

numbers = {12, 45, 23, 67, 34, 89}

maximum = max(numbers)


minimum = min(numbers)

print("Maximum value:", maximum)
print("Minimum value:", minimum)
'''
#20. Create a set of 5 numbers and calculate the total using sum().
'''

numbers = {10, 20, 30, 40, 50}


total = sum(numbers)


print("Total:", total)
'''
#21. Create a set of student marks. Count the number of unique marks using len().
'''

marks = {85, 90, 75, 85, 95, 90, 80}

total = len(marks)


print("Unique marks:", marks)
print("Total unique marks:", total)

'''

#22. Create {45, 12, 78, 23, 56, 9}. Display the values in ascending order using sorted().
'''

numbers = {45, 12, 78, 23, 56, 9}


result = sorted(numbers)

print("Ascending order:", result)
'''
#23. Create a set of 6 numbers. Use max(), min(), sum(), len(), and sorted() to display the maximum, minimum, total, count, and sorted values.
# Create a set of 6 numbers
'''
numbers = {45, 12, 78, 23, 56, 9}


print("Maximum value:", max(numbers))


print("Minimum value:", min(numbers))


print("Total:", sum(numbers))


print("Count:", len(numbers))


print("Sorted values:", sorted(numbers))
'''
#24. A training institute has two batches. Create one set containing students in Batch A and another containing students in Batch B. Display all unique students, students common to both batches, and students only in Batch A.

# Create two sets of students

batch_A = {"Mandar", "Rahul", "Amit", "Priya", "Sneha"}
batch_B = {"Rahul", "Priya", "Rohan", "Neha", "Karan"}

'''
unique_students = batch_A | batch_B

common_students = batch_A & batch_B

only_batch_A = batch_A - batch_B


print("All unique students:", unique_students)
print("Common students:", common_students)
print("Students only in Batch A:", only_batch_A)
'''
#25. Create a set of product prices. Display the highest price, lowest price, total of all prices, number of unique prices, and prices in ascending order.
# Create a set of product prices
'''
prices = {500, 1200, 800, 1500, 600, 1000}


print("Highest price:", max(prices))


print("Lowest price:", min(prices))

print("Total of all prices:", sum(prices))


print("Number of unique prices:", len(prices))


print("Prices in ascending order:", sorted(prices))
'''

