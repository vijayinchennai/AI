import itertools

Str="India is my country"
test=(Str.split(" "))
print(test[3])
print(len(test))
for i in Str:
    print(i)
for i in range(100,0,-1):
    print(i)
for i in range(1,10,2):
    print(i)
for i in Str:
    print(i)
for i in test:
    print(i)
#for i in itertools.cycle(test):
 #   print(i)

a="adfdfybc"
b=a[2:5:-1]
print(b)
if a==b:
    print(a)
else:
    print(b)
a=1
b=8
while a<b:
    print(a)
    a=a+1


