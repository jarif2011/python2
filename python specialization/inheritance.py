#parent class
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(self.name)
        print(self.age)
jarif=Person("jarif",14)
leticia=Person("leticia",14)
david=Person("david",14)
jarif.display()
leticia.display()
david.display()
class Student(Person):
    def __init__(self, name, age,grade, fav_subject):
        Person.__init__(self,name,age)
        self.grade=grade
        self.fav_subject= fav_subject
def study():
            print("We are studying")
            
jarif=Student("Jarif",14,8,"English")

leticia=Student("Leticia",14,9,"Maths")

david=Student("David",14,11,"Physical Education")

print(jarif.fav_subject)

print(leticia.fav_subject)

print(david.grade)

jarif.study()

david.display()

leticia.study()    


