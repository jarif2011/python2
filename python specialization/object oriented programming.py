class Bird:
    wings=2
    claws=2
    beak=1
    lay_eggs= True
    can_fly= True
    def fly(self):
         print("The bird is flying")
pigeon = Bird()
parrot=Bird()
crow=Bird()
print(pigeon.wings)
print(parrot.lay_eggs)
print(crow.beak)
parrot.fly()

