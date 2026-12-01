#Tuples:-
#1. Create a tuple named student contain
#ing your name, age, course name and a Boolean value. Print the complete tuple.
'''
student=("mandar",26,"bca",True)
print(student)
'''
#2. Create a tuple named mixed_data containing an integer, a float, a string and a Boolean value. Print each element on a separate line using a for loop.
'''
Mixed_data=("Adayayan",30.78,10,True)
for i in Mixed_data:
    print(i)
'''
#3. Create a tuple of five subject names. Print the first element,
#third element and last element using positive indexing.
'''
subject=("English","Science","Hindi","computer","Maths")
print(subject[0])
print(subject[3])
print(subject[-1])
'''
#4. Create a tuple containing the numbers 5, 10, 15, 20, 25, 30 and 35. Print
#the elements from index 1 to index 4 using slicing.
'''
numbers=(5,10,15,20,25,30,35)
print(numbers[1:4])
'''
#5. Using the same tuple, print the first three elements,
#the last three elements and the complete tuple in reverse order.
'''
subjects = ("Python", "Java", "C", "HTML", "SQL")

print(subjects[:3])

print(subjects[-3:])

print(subjects[::-1])
'''
#6. Create a tuple of five employee names. Use a for loop to display every employee name.
'''
employees = ("Mandar", "Rahul", "Amit", "Sagar", "Rohit")

for name in employees:
    print(name)
'''
#7. Create two tuples containing five numbers each.
#Join them using the concatenation operator (+) and print the result.
'''
tuple1 = (10, 20, 30, 40, 50)
tuple2 = (60, 70, 80, 90, 100)

result = tuple1 + tuple2

print(result)
'''
#8. Create a tuple of three programming languages. Repeat the tuple four times using
#the repetition operator (*) and print the result.
'''
languages = ("Python", "Java", "C")

result = languages * 4

print(result)
'''
#9. Create a tuple of numbers.
#Check whether the number 25 is present using the in operator.
'''
numbers = (10, 20, 25, 30, 40, 50)
print(25 in numbers)
'''
#10. Create a tuple of fruits.
#Check whether 'Mango' is not present using the not in operator.
'''
fruits = ("Apple", "Banana", "Orange", "Grapes")
print("Mango"not in fruits)
'''
#11. Create a tuple of five city names.
#Check whether 'Pune' and 'Delhi' are present in the tuple and
#print the results.
'''
cityes=("pune","nashik","Hydrabad","mumbai","sambhajinagar")
print("pune" in cityes)
print("Delhi"in cityes)
'''
#12. Create a tuple named old_tuple. Delete the complete tuple using del.
#Try printing it afterward and observe the result.
#(The final print statement will raise an error.)
'''
old_tuple = (10, 20, 30, 40, 50)

del old_tuple

print(old_tuple)
'''
#13. Create a tuple containing the values 12, 24, 36, 48, 60.
#Find and print the total number of elements using len().
'''
values=(12,24,36,48,60)
print(len(values))
'''
#14. Create a tuple of numbers and find the largest value using max().
'''
values=(12,24,36,48,60)
print(max(values))
'''
#15. Create a tuple of numbers and find the smallest value using min().
'''
values=(12,24,36,48,60)
print(min(values))
'''
#16. Create a tuple containing 10, 20, 30, 40, 50.
#Calculate the total of all elements using sum().
'''
num=(10, 20, 30, 40, 50)
print(sum(num))
'''
#17. Using the same numeric tuple, calculate and print the average.
#Use sum() and len().
'''
num=(10, 20, 30, 40, 50)
print(sum(num)/len(num))
'''
#18. Create a tuple containing 10, 20, 10, 30, 10, 40.
#Count how many times 10 appears using the count() method.
'''
num=(10,20,10,30,10,40)
print(num.count(10))
'''
#19. Create a tuple of numbers.
#Find and print the index position of 40 using the index() method.
'''
num=(10,20,10,30,10,40)
print(num.index(40))
'''
#20. Create a tuple of names with one name repeated more than once.
#Count how many times that name appears.
'''
names = ("Mandar", "Rahul", "Amit", "Mandar", "Sagar", "Mandar")
print(names.count("Mandar"))
'''
#21. Create a tuple of marks.
#Display the highest mark, lowest mark, total marks,
#number of students and average marks using suitable tuple functions.
'''
marks = (85, 90, 75, 60, 95)

print("Highest Mark:", max(marks))

print("Lowest Mark:", min(marks))

print("Total Marks:", sum(marks))

print("Number of Students:", len(marks))

print("Average Marks:", sum(marks) / len(marks))
'''
#22. Create two numeric tuples. Join them, then display the length, maximum, minimum and sum of the combined tuple.
'''
tuple1 = (10, 20, 30, 40, 50)
tuple2 = (60, 70, 80, 90, 100)

result = tuple1 + tuple2

print("Combined Tuple:", result)
print("Length:", len(result))
print("Maximum:", max(result))
print("Minimum:", min(result))
print("Sum:", sum(result))
'''
#23. Create a tuple containing the sales values of seven days. Print all values using a for loop, then calculate the total and average sales.
'''
sales = (1000, 1500, 2000, 2500, 1800, 2200, 3000)

for i in sales:
    print(i)
total = sum(sales)
average = total / len(sales)

print("Total Sales:", total)
print("Average Sales:", average)
'''
#24. Create a tuple of student marks.
#Use max() and min() to display the highest and lowest marks.
#Also display how many marks are stored.
'''
marks = (85, 90, 75, 60, 95, 80)

print("Highest Marks:", max(marks))

print("Lowest Marks:", min(marks))

print("Total Number of Marks:", len(marks))
'''
#25. Create a tuple of product prices. Check whether 500 is present, count how many times 250 appears, and find the index of 750.
'''
prices = (250, 500, 750, 250, 1000, 250, 1500)

print("Is 500 present?", 500 in prices)

print("250 appears:", prices.count(250), "times")

print("Index of 750:", prices.index(750))
'''
#26. Create two tuples: one containing morning batch topics and another containing evening batch topics. Concatenate them and print the combined topics.
'''
morning_batch = ("Python", "Java", "HTML", "CSS")

evening_batch = ("JavaScript", "SQL", "Django", "Flask")

combined_topics = morning_batch + evening_batch

print("Combined Topics:", combined_topics)

'''
#27. Create a tuple of numbers from 1 to 10. Print the elements at even index positions using slicing, then print the tuple in reverse order.
'''
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print("Even Index Elements:", numbers[::2])
print("Reverse Tuple:", numbers[::-1])
'''

    











