#Write a program to understand how the value error exception works?
try:
    num1_user=int(input("Enter a number: "))
    num2_user=int(input("Enter a second number: "))
    print("Here are your numbers :",num1_user,num2_user)
except Exception as e:
    print("error occured",e)
finally:
    print("Hellooooo, user.")