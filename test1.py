#Test
#1 create an empty list and append  the number from 1 to 10 using loop
li1=[]
for i in range(1,11):
    li1.append(i)
print(li1)
#2 append your name to an exiting list of fruits=["mango","banana","apple"]
fruits=["mango","bannana","apple"]
fruits.append("kiwi")
print(fruits)

numbers=[10,20,30,40]
numbers.append(50)
print(numbers)
#4
li1=[10,20,30]
li1.extend([40,50,60])
print(li1)

li2=["m","a","n","d","a","r"]
li2.extend(["a","b"])
print(li2)

li3=[11,78,89,80,76]
li3.insert(2,99)
print(li3)

li4=[24,25,26,27]
li4.insert(0,22)
print(li4)

li5=[10,20,30,40]
li5.insert(2,"Middle")
print(li5)

li6=[5,10,15,20]
li6.remove(15)
print(li6)

li6.remove(100)
print(li6)

li7=[5,9,10,89]
li7.pop(3)
print(li7)

li8=[100,200,300]
li8.pop(0)
print(li8)

li9=[23,98,78,56,45]
li9.clear()
print(li9)



li10=[23,758,948,747,849,636]
li10.clear()
print(li10)

li10.append(78)
li10.append(98)
print(li10)




















