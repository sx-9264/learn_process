class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = {"chinese": 0, "math": 0, "english": 0}

    def set_grades(self,course,grade):
        if course in self.grades:
            self.grades[course] = grade

    def get_grades(self):
        print(f"学生{self.name} (学号：{self.student_id})的成绩为：")
        for course in self.grades:
            print(f"{course}: {self.grades[course]}分")

you = Student("郁金香","10086")
you.set_grades("chinese",105)
you.set_grades("math",132)
you.set_grades("english",115)
you.get_grades()