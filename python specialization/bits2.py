#find the position of the bit in the number
def setornot(number,n):
    mask=1
    if(n & mask)==1 or(n & mask)==0:
        if number & (1<<(n-1)):
            print("it is A SET")
        else:
            print("it is not A SET")


number=int(input("Enter a number"))
n=int(input("Enter the bits position"))

setornot(number,n)
