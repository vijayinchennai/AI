import datetime

print("Program for Strings")
Str="vinayagar Thunai"

print(Str.upper())
print(Str.find("a",6))

print(Str.rfind("a")) #check the iteration from right to left.
print(Str.find("a",6,8))
print(Str.index("a",6,8))
print(datetime.datetime.now())
print(len(Str))
print(Str)
print(Str.capitalize())
print(Str.count("ay"))
print(Str.casefold()) # used in international symbols adn convert it to lower
print(Str.center(21,'*'))#centers the data with space default or character
print(Str.endswith("ai")) #returns true if the end string matches
text = "Name\t\tAge\tCity"
print(text.expandtabs(20))
name="Vijay is a {} man"
name=name.format("very decent")
print(name)
Str="!@#"
print(Str.isalnum())
Str="⁶"
print(Str.isdigit())
Str="345 "
print(Str.isnumeric(), Str.isdecimal())
Str="   \t  \n"
print(Str.isspace())
Str,Sstr= "India", "james"
print(Str.istitle(), Sstr.istitle())
print(Str.swapcase())
print(Str.zfill(78))

Words = ["Python", "is", "fun"]
sentence = '*'.join(Words)
print(sentence)
print(sentence) # Python is fun
spl="   India is my country"
oversplitted=(spl.split())
print(oversplitted[2])
print(len(oversplitted))
Str="aaaVijayaaa"
print(Str.strip("a"))
print(Str.ljust(20))
print(Str.ljust(20,"*"))
Sstr= "My middle value"
print(Sstr[3:9])

#right letters
print("India"[-3:])
#left letters
print("India"[:3])
tab=Sstr.maketrans({"M":"_","e":">"})
print(Sstr.translate(tab))
print(Sstr.removeprefix("My"))
print(len(Sstr))
Sstr.rsplit()
