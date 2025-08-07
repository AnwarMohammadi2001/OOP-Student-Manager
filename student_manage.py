class Students:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age 
        self.grades = grades

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grades: {self.grades}")

    def avrage(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def is_passed(self):
        if self.avrage() >= 60:
            return f"{self.name} : Passed"
        else:
            return f"{self.name} : Rejected"



ali = Students("Ali", 18, [40, 50, 90])


# display Ali information
ali.show_info()
print("Avrage:", ali.avrage())
print("Is Passed:", ali.is_passed())

# display fatimah information
print("---------------------------")
fatimah = Students("Fatimah", 16, [40, 50, 30])
fatimah.show_info()
print("Avrage:", fatimah.avrage())
print("Is Passed:", fatimah.is_passed())
