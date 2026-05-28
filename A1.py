class Person(object):
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)

class Employee(Person):
    def __init__(self, name, idnumber, salary, post):
            self.salary = salary
            self.post = post
            Person.__init__(self, name, idnumber)

a = Employee('Prachi', 'id20210401', 150000, "Intern")
a.display()
print(a.salary)
print(a.post)
print("\n")

b = Employee('Pihu', 'id234510341', 15000000, "Manager")
b.display()
print(b.salary)
print(b.post)