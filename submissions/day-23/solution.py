class Person:
    def __init__(self,name): self.name=name
    def introduce(self): return f"My name is {self.name}."
class Student(Person):
    def __init__(self,name,course,mark):
        super().__init__(name); self.course=course; self.mark=mark
    @property
    def mark(self): return self._mark
    @mark.setter
    def mark(self,value):
        if not 0<=value<=100: raise ValueError("Mark must be 0-100")
        self._mark=value
