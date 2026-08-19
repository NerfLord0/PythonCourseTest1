class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def details(self):
        return(f'{self.name} earns {self.salary} and manages a team of {self.team_size}')

class Developer(Employee):

    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def details(self):
        return(f'{self.name} earns {self.salary} and codes in {self.programming_language}')


m = Manager("Asha", 80000, 5)
d = Developer("Ravi", 60000, "Python")

print(m.details())
print(d.details())