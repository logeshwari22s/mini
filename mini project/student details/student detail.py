class student:
    def __init__(self,name,register_number,dept,subject,phone_number,place):
        self.name = name
        self.register_number = register_number
        self.dept = dept
        self.subject = subject
        self.phone_number = phone_number
        self.place = place
    def display(self):
        print("name:",self.name)
        print("register_number:",self.register_number)
        print("dept:",self.dept)
        print("subject:",self.subject)
        print("phone_number:",self.phone_number)
        print("place:",self.place)
s1 = student(
    "anisha merlin g s",
    192323014,
    "agriculture",
    "python",
    7826090927,
    "chennai"
)
s2 = student(
    "madhumitha m",
    192323004,
    "agriculture",
    "python",
    7305975159,
    "chennai"
)
s3 = student(
    "c s brindha",
    192323006,
    "agriculture",
    "python",
    7798227123,
    "chennai"
)
s1.display()
s2.display()
s3.display()
