#dictionary in python
#1. Student Marks Dictionary Create a dictionary containing the names of five students and their marks. Print the complete dictionary and then display the marks of one student by using that student's name as the key
'''
students = {
    "Mandar": 85,
    "Rahul": 78,
    "Amit": 90,
    "Priya": 88,
    "Sneha": 92
}


print(students)
print("Mandar's Marks:", students["Mandar"])
'''
#2. Duplicate Key Handling Create a dictionary with the following data: {"Amit": 75, "Neha": 82, "Rahul": 68}. Add another entry using the key "Neha" with a new mark of 91. Print the dictionary and observe which value is retained for "Neha".
'''
students = {
    "Amit": 75,
    "Neha": 82,
    "Rahul": 68
}
students["Neha"] = 91

print(students)
'''
#3. Update Multiple Values Create a dictionary of five employees and their salaries. Update the salary of two employees using their names as keys. Display the dictionary after updating it.
'''
employees = {
    "Amit": 25000,
    "Rahul": 30000,
    "Neha": 28000,
    "Priya": 35000,
    "Sneha": 32000
}


employees["Amit"] = 30000
employees["Priya"] = 40000

print(employees)
'''
#Create a dictionary of six students and their marks. Remove the student named "Karan" by using pop(). Print the dictionary before and after deletion.
'''
students = {
    "Amit": 85,
    "Neha": 90,
    "Rahul": 75,
    "Karan": 80,
    "Priya": 88,
    "Sneha": 92
}
print("Before Deletion:", students)

students.pop("Karan")

print("After Deletion:", students)
'''
#5. Remove the Last Added Entry Create a dictionary containing the names and ages of five people. Use popitem() to remove the last inserted entry. Display the updated dictionary.
'''
people = {
    "Amit": 25,
    "Rahul": 28,
    "Neha": 22,
    "Priya": 26,
    "Karan": 30
}

print("Before Deletion:", people)

people.popitem()

print("After Deletion:", people)

'''
#6. Display Only Dictionary Keys Create a dictionary containing product names and their prices. Use keys() to display only the product names.
'''
products = {
    "Laptop": 55000,
    "Mobile": 25000,
    "Keyboard": 1500,
    "Mouse": 500,
    "Monitor": 12000
}

print("Product Names:", products.keys())
'''
#7. Display Only Dictionary Values Create a dictionary containing five subject names and their marks. Use values() to display only the marks.
'''
subjects = {
    "Python": 90,
    "Java": 85,
    "SQL": 80,
    "HTML": 88,
    "CSS": 75
}


print("Subject Marks:", subjects.values())
'''
#8. Display Key-Value Pairs Create a dictionary containing the names of five cities and their PIN codes. Use items() to display each key-value pair
'''
cities = {
    "Pune": 411001,
    "Mumbai": 400001,
    "Delhi": 110001,
    "Nashik": 422001,
    "Nagpur": 440001
}


for key, value in cities.items():
    print(key, ":", value)

'''
#9. Print Values Using a for Loop Create a dictionary of five students and their percentages. Use a for loop with values() to print only the percentages, one per line.
'''
students = {
    "Amit": 85,
    "Rahul": 78,
    "Neha": 92,
    "Priya": 88,
    "Karan": 75
}


for marks in students.values():
    print(marks)


'''
#10. Print Keys and Values Using a for Loop Create a dictionary of five mobile phone brands and their prices. Use a for loop to print each brand and its price in the format: Brand : Price.
'''
mobiles = {
    "Samsung": 25000,
    "Apple": 60000,
    "OnePlus": 35000,
    "Vivo": 20000,
    "Oppo": 18000
}


for brand, price in mobiles.items():
    print(brand, ":", price)
'''
#11. Find a Student's Marks Create a dictionary of at least six students and their marks. Ask the user to enter a student name. If the name exists in the dictionary, print that student's marks; otherwise, display a suitable message.
'''
students = {
    "Amit": 85,
    "Rahul": 78,
    "Neha": 92,
    "Priya": 88,
    "Karan": 75,
    "Sneha": 90
}


name = input("Enter student name: ")


if name in students:
    print(name, "marks:", students[name])
else:
    print("Student not found!")
    
'''
#12. Count Students Who Passed Create a dictionary of at least eight students and their marks. Use a for loop to count how many students scored 40 or more. Print the total number of passed students.
'''
students = {
    "Amit": 85,
    "Rahul": 35,
    "Neha": 92,
    "Priya": 38,
    "Karan": 75,
    "Sneha": 90,
    "Raj": 45,
    "Pooja": 30
}

count = 0

13. Find the Highest Scorer Create a dictionary of five students and their marks. Use a for loop to find and print the student name with the highest marks. Do not use max() to find the answer.
for marks in students.values():
    if marks >= 40:
        count = count + 1

print("Total Passed Students:", count)

'''
#13. Find the Highest Scorer Create a dictionary of five students and their marks. Use a for loop to find and print the student name with the highest marks. Do not use max() to find the answer.
'''
students = {
    "Amit": 85,
    "Rahul": 78,
    "Neha": 92,
    "Priya": 88,
    "Karan": 75
}

highest_marks = 0
highest_scorer = ""

for name, marks in students.items():
    if marks > highest_marks:
        highest_marks = marks
        highest_scorer = name

print("Highest Scorer:", highest_scorer)
print("Highest Marks:", highest_marks)

'''
#14. Increase All Product Prices Create a dictionary of five products and their prices. Use a for loop to increase every price by 10%. Store the updated prices in the dictionary and print the final dictionary.
'''
products = {
    "Laptop": 50000,
    "Mobile": 20000,
    "Keyboard": 1000,
    "Mouse": 500,
    "Monitor": 10000
}


for product, price in products.items():
    products[product] = price + (price * 10 / 100)


print("Updated Product Prices:", products)

'''
#15. Separate High and Low Marks Create a dictionary of seven students and their marks. Use a for loop to print the names of students who scored 75 or more as "High Scorers" and the remaining students as "Needs Improvement".
'''
students = {
    "Amit": 85,
    "Rahul": 65,
    "Neha": 92,
    "Priya": 70,
    "Karan": 78,
    "Sneha": 55,
    "Raj": 88
}

for name, marks in students.items():
    if marks >= 75:
        print(name, ":", "High Scorers")
    else:
        print(name, ":", "Needs Improvement")
'''
#16. Create a New Dictionary Create a dictionary of five employees and their salaries. Use a for loop to create a second dictionary containing only employees whose salary is greater than 30,000. Print the new dictionary.
'''
employees = {
    "Amit": 25000,
    "Rahul": 35000,
    "Neha": 40000,
    "Priya": 28000,
    "Karan": 45000
}

new_employees = {}

for name, salary in employees.items():
    if salary > 30000:
        new_employees[name] = salary

print("Employees with salary greater than 30000:")
print(new_employees)
'''
#17. Search for a Product Create a dictionary containing product names and stock quantities. Ask the user to enter a product name. If it is available, display its stock quantity; otherwise, print "Product not found".
'''
products = {
    "Laptop": 10,
    "Mobile": 15,
    "Keyboard": 20,
    "Mouse": 25,
    "Monitor": 8
}

name = input("Enter product name: ")


if name in products:
    print("Stock Quantity:", products[name])
else:
    print("Product not found")
'''
#18. Dictionary Summary Create a dictionary containing the names and marks of six students. Using a for loop, display every student's name and marks, calculate the total marks, and calculate the average marks.
'''
students = {
    "Amit": 85,
    "Rahul": 78,
    "Neha": 92,
    "Priya": 88,
    "Karan": 75,
    "Sneha": 82
}

total = 0

for name, marks in students.items():
    print(name, ":", marks)
    total = total + marks

average = total / len(students)

print("Total Marks:", total)
print("Average Marks:", average)
'''





