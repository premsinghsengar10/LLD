
class Teacher:
    def __init__(self, name :str):
        self.__name : str = name

    def add_student(self) -> str:
        return self.__name

    def get_teach(self,s : "Student") -> None:
        print(f"{self.__name} is teaching  : {self.__name}")


class Student:
    def __init__(self, name :str):
        self.__name : str = name

    def add_teacher(self) -> str:
        return self.__name


teacher1 = Teacher("Mr. Smith")
student1 = Student("John")

teacher1.get_teach(student1)
