from research import Research
from university import University


class Student(University, Research):
    def about(self):
        print("Hi I am Kiran, research student at ABC")
