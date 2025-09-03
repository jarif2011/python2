#palindrome number 
num=int(input("Enter a number"))
original_num=num
reversed_num=0
#reverse the number
while num >0:
    digit=num%10
    reversed_num_=reversed_num*10+digit
    num //=10
    if original_num==reversed_num:
        print("number is a palindrome number")
    else:
        print("number is not a palindrome number")