from pydantic import BaseModel, EmailStr, Field


class Student(BaseModel):
    name: str = "Aarav"
    age: int | None = None
    email: EmailStr
    cgpa: float = Field(default=5.0, ge=0, le=10)


# Pydantic types validate karta hai aur "20" ko integer 20 bana deta hai.
student_data = {"age": "20", "email": "aarav@example.com", "cgpa": 8.2}
student = Student(**student_data)

print(student.model_dump())
print(type(student.age).__name__)
print(student.model_dump_json())
