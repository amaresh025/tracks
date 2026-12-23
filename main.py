class Student:
    def __init__(self, name, cls, roll_no):
        self.name = name
        self.cls = cls
        self.roll_no = roll_no

    def student(self):
        return {
            "name": self.name,
            "class": self.cls,
            "roll_no": self.roll_no
        }




student_1 = Student("name","BCA", 100)
print(student_1.student())
