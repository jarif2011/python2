#Time complexity to show the dependance 
def print_iteration(num):
    iteration=0
    for  i in range(1, num+1) :
        iteration=iteration+1
    print("The number of iteration are",iteration)

print_iteration(10)
print_iteration(20)
print_iteration(30)
#Conclusion-The time taken to excute the code will depend on the number input
#bigger the number ,time taken will be higher.
