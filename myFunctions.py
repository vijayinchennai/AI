def Palindrome(String):
    pal=String[::-1]
    if pal==String:
        print("Palindrome")
    else:
        print("Not Palindrome")

def Fibo(Number):
    a=int(input("Enter a Number"))
    b=int(input("Enter another Number"))

    for i in range(Number):
        c=(a+b)
        a=b
        b=c
        print(c)

Fibo(20)
Palindrome("MalayalaM")

