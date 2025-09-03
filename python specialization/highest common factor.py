large=int(input("enter the largest number"))
small=int(input("enter the smallest number"))

while small:
    numberstore=small
    small=large % small
    large=numberstore
    print("the hcf is",large)

