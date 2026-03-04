class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."

    def birthday(self):
        self.age += 1
        return f"{self.name} is now {self.age} years old."


# Example usage
person = Person("Alice", 30)
print(person.greet())
print(person.birthday())
