first_number = int(input("please enter first number :"))
second_number = int(input("please enter second number :"))
total = first_number * second_number

if  total > 0 :
    print(f"The result is positive.{total}")
elif total < 0:
    print(f"The result is negative.{total}")
else :
    print(f"The result is positive and negative.{total}")