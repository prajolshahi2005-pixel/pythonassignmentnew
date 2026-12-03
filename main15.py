number=input("enter the number here:")
if number>0:
    print("the number is positive")
elif number==0:
    print("the number is zero")
else number<0:
    print("the number is negative")
    
    
    
    
character=input("enter the character").lower()
if character.isalpha:
    if character in "aeiou":
        print("the character is vowel:")
    else:
        print("the character is consonant")


number=input("enter the number (1-100):")
if number==1 or number<100:
    print("the number between 1 and 100")
else:
    print("error")

num=input("Enter a  number ")
if num%2==0:
    print("number is even")

else:
    print("number is odd")