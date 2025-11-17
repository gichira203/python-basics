class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

        def greeting(self):
            print(f"Hello {self.name}!")
class student(person):
    def __init__(self,name,age):
        super().__init__(name,age)
        self.score=100
        def greeting(self):
            print(f"Hello {self.name}!")
t1=student("Frank",40)
t1.teach(0)

