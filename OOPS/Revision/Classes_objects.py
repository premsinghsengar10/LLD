class Student:
    # attributes
    name = ""
    age = 0
    gender = ""

    # methods

    def __init__(self):
        print("Constructor called")
        
    def set_info(self):
        self.name = input("Enter name: ")
        self.age = int(input("Enter age: "))
        self.gender = input("Enter gender: ")

    def set_info_with_params(self, name:str, age:int, gender:str):
        self.name = name
        self.age = age
        self.gender = gender


    def display(self):
        print(f"Self = {self}")
        print(f"Name:", self.name, "Age:", self.age, "Gender:", self.gender)


s1 = Student()
s1.name = "John"
s1.age = 20
s1.gender = "Male"

print(s1.name)
s1.display()

s2 = Student()
s2.name = "Alice"
s2.age = 22
s2.gender = "Female"

print(s2.name)
s2.display()

# s3 = Student()
# s3.set_info()
# s3.display()

s4 = Student()
s4.set_info_with_params("Raj",25,"Male")
s4.display()