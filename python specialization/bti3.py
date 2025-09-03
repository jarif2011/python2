def odd_occur(arr):

    result=0

    for i in arr:

        result = result ^ i

    return result


arr=[]

num=int(input("Enter the size of the array- number of items in the list "))

while (num):

    n=int(input("Enter the number to be added in the list "))

arr.append(n)

num=num-1

print("Odd occuring number is ", odd_occur(arr))
