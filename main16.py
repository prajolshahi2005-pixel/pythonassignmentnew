num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
operator=input("enter your operator:")
if operator=="+":
    print("sum is:", num1+num2)
elif operator=="-":
    print("sub is :",num1-num2)
elif operator=="/":
    print("div is :",num1/num2)
elif operator=="*":
    print("multi is :",num1*num2)
if operator==0:
    print("nothing")