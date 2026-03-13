a=4
if a==4:
    print(a)
b=input("Enter a number")
print(b)
if int(b)<10 and a>2:
   print("IF")
else:
    print("else")

if int(b)>2:
    print("1")
elif int(b)>6:
    print("2")
c=int(b)
match c:
    case 1:
        print("Case 1")
    case 2:
        print("Case 2")
    case _:
        print("Default")

while c!=0:
    print(f"Inside while block {c} {c-1}")
    c=c-1

print(str(c)+"hi")