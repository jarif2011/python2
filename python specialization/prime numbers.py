primenumber=[]
#number divisibility
for i in range(2,11):
    isprime=True
    for j in range(2,11):
        if i%j==0:
            is_prime=False
            break
        else:
            primenumber.append(i)
print("the prime numbers between 1-10 are", primenumber)

