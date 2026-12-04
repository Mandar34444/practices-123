#oops in python:-
class Student:
    name="Mandar"
    city="pune"
    def study(self):
        print("My study time is 4 Hours")
stu1=Student()
print(stu1.name)
print(stu1.city)
stu1.study()

class Emp:
    name="ABC"
    salary=0
    def __init__(self,salary):
        print("My salary=",salary)
    def wtime(self,your_time):
        print("My working time is",your_time)
emp1=Emp(100000)
emp2=Emp(200000)
emp1.name="Dipti"
print("my name is a",emp1.name)
emp1.wtime(5)
print("my name is a",emp2.name)
emp2.wtime(6)
