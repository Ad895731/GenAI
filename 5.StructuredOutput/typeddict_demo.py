from typing import TypedDict


class Person(TypedDict):
    name: str
    age: int


# TypedDict editor ko types batata hai. Run karte waqt Python age ko check nahi karta.
person: Person = {"name": "Aarav", "age": "20"}
print(person)
print(type(person["age"]).__name__)
