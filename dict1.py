#Dictionary in python
di1={}
print(di1)
#2 orderd
di2={1:10,2:20,3:30,4:40,5:50}
print(di2)
#Hetrogenious Key
di3={1:10,"pune":20,False:30,98.67:40}
print(di3)

#Hetrogenious value
di3={1:"pune",2:True,3:30,98.67:40}
print(di3)

#Allowed duplicate values but not allows duplicate keys:-
di5={1:10,2:10,3:10,4:10,5:10}
print(di5)
di6={1:10,1:20,1:30,1:40,1:50}
print(di6)
# Built in methods in python:-
dic7={5:50,1:10,2:20,3:30,4:40}
print(dic7)

print(max(dic7))
print(min(dic7))
print(sum(dic7))
print(sorted(dic7))
print(sorted(dic7,reverse=True))
#Built in methods:-
#insertion:-
dic7[6]=60
print(dic7)
dic7.update({7:70,8:80,9:90})
print(dic7)
#Deletion
dic7.popitem()
print(dic7)
dic7.pop(3)
print(dic7)
dic7.clear()
print(dic7)

di8={1:10,2:20,3:30,4:40,5:50}
print(di8)

print("1 Keys")
print(di8.keys())
for k in di8.keys():
    print(k)

print("2 values")
print(di8.values())
for v in di8.values():
    print(v)

print("3 items")
print(di8.items())
for i in di8.items():
    print(i)



    



    
    









