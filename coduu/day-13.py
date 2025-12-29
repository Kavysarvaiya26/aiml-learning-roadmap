class Employee:
    def __init__(self, name,salary):
        self.name = name 
        self.salary = salary


class developer(Employee):
    def __init__(self,programming_language):
        self.programming_language = programming_language 

    def info(self):
        print(f"my name is {self.name} and my programing_lanuguange is {self.programming_language} and my salary is {self.salary}")

a  = Employee("kavy",45000,"it")
b  = Employee("bhavin",25000, "aiml")

a.info()
b.info()

