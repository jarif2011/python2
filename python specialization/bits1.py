#Count the numbers of bits-zeroes and ones

def numofbits(n):
    ones=0
    zeros=0
    while(n):
        if(n & 1==1):
            ones=ones+1
        else:
            zeros=zeros+1
        n>>=1
    print("The number of ones are",ones)
    print("The number of zeros",zeros)

number=int(input("Enter your number"))
numofbits(number)
