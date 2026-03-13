T=["a","b","c"]
print(T[0])
print(type(T))

mixed=["alpha",200,4.5,False,T]
print(mixed[4])
print(type(mixed[4]))

print(len(mixed))
mixed.append(['x','y','z'])
print(mixed)

myitem=(mixed.__getitem__(4))
print(myitem[2])

mixed.__delitem__(1)
print(mixed)
mixed.__setitem__(1,"Vijay")
print(mixed)

print(mixed.__contains__(False))