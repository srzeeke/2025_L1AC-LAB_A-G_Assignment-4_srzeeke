from functools import singledispatchmethod

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method overloading using @singledispatchmethod
    @singledispatchmethod
    def introduce(self, audience=None):
        return f"I'm {self.name}, {self.age} years old."

    @introduce.register
    def _(self, audience: str):
        if audience.lower() == "formal":
            return f"Good day, I am {self.name}, aged {self.age} years."
        elif audience.lower() == "casual":
            return f"Hey, I'm {self.name}, {self.age} years old!"
        else:
            return f"Hi, I'm {self.name}."

    @introduce.register
    def _(self, audience: bool):
        if audience:
            return f"NAME: {self.name}, AGE: {self.age}"
        else:
            return f"I'm {self.name}, {self.age} years old."


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Overriding parent method
    def introduce(self, audience=None):
        base_intro = super().introduce(audience)
        return f"{base_intro} I teach {self.subject}."


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    # Overriding parent method
    def introduce(self, audience=None):
        base_intro = super().introduce(audience)
        return f"{base_intro} I am in grade {self.grade}."


print("=== Person Introduction with Method Overloading ===")

teacher = Teacher("Mr. Smith", 40, "Math")
student = Student("Alice", 16, 10)

# Using overloaded introduce method
print("Teacher introductions:")
print(teacher.introduce())           # Default
print(teacher.introduce("formal"))   # Formal version
print(teacher.introduce("casual"))   # Casual version
print(teacher.introduce(True))       # Boolean version

print("\nStudent introductions:")
print(student.introduce())           # Default
print(student.introduce("casual"))   # Casual version