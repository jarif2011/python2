def checkequality(number1,number2):
    if(number1 ^ number2) !=0:
        print("the numbers are not equal") 
    else:
        print("both of the numbers are equal")

number1=int(input("Enter the first number"))
number2=int(input("Enter the second number"))

checkequality(number1,number2)

