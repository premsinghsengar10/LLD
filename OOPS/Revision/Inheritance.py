class Animal:
    def __init__(self,name :str,age :int):
        self.name  = name
        self.age = age

    def eat(self):
        print("I am eating")

    def sleep(self):
        print("I am sleeping")

class Dog(Animal):

    def __init__(self,name :str,age :int, breed :str):
        super().__init__(name,age)
        self.breed = breed

    def bark(self):
        print("I am barking")

    def display(self):
        print(f"My name is {self.name}, I am {self.age} years old, and I am a {self.breed}")

dog = Dog("Buddy", 3, "Golden Retriever")
dog.bark()
dog.eat()
dog.sleep()
dog.display()