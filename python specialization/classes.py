class family:
    def __init__(self,name,age,sports,gender):
        self.name=name
        self.age=age
        self.gender=gender
        self.sports=sports
        def eat(self):
            print("lets eat dinner")
son=family("jarif","14","male","soccer")
son2=family("zaeem","11","soccer","")

print(son.age)
print(son.sports)

print(son2.age)
print(son2.gender)
