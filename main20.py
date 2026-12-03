# 9
 
light = input("Enter a light (red, yellow, green): ").strip().lower()
 
if light == "red":
    print("Stop! Do not move.")
elif light == "yellow":
    print("Slow down and prepare to stop.")
elif light == "green":
    print("Go! Safe to proceed.")
else:
    print("Error: Invalid color. Please enter red, yellow, or green.")
 
# 10

 
 
 
print("=============================================")
age = int(input("Enter your age: "))
income = int(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))
 
if age >= 21 and age <= 60 and income >= 30000 and credit_score >= 700:
    print("You are eligible")
else:
    print("You are not eligible")
 
# 11
 
 
work_year=int(input("Enter your service year"))
salary=int(input("ENter your salary"))
 
if work_year >= 5:
    print( f"Your are eligible for bonus,now your bonus + salary is : {salary + 5/100 * salary}")
 
else:
    print("Not eligible")
 
num = int(input("Enter a number: "))
 
if num % 3 == 0 and num % 5 == 0:

    print("Fizz Buzz")

elif num % 3 == 0:

    print("Fizz")

elif num % 5 == 0:

    print("Buzz")

else:

    print(num)
 