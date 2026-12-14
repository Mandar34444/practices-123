# Set in python:-
s1=set()
print(s1)

#2 unorded,Hetrogenoues,does not allow duplicate element
s2={10,20,30,40,50,"pune",98.55,False,10,10,10}
print(s2)
#3 built in function in sets
s3={10,20,30,40,50}
print(max(s3))
print(min(s3))
print(sum(s3))
print(len(s3))
print(sorted(s3))
print(sorted(s3,reverse=True))
#built in method
#mutable
s3.add(60)
print(s3)
s3.update({70,80,90})
print(s3)
#Removal
s3.pop()
print(s3)

s3.remove(50)
print(s3)

s3.clear()
print(s3)

s11={10,20,30,40,50}
s22={40,50,60,70,80}
print("union")
print(s11 | s22)

print("intersection")
print(s11 & s22)
print(s22 & s11)

print("diffrance")
print(s11 - s22)
print(s22 - s11)









