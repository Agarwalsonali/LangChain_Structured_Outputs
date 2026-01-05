from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=8, description="A decimal value representing the cgpa of the student")                        # Builtin validation

new_student = {'name': 'nitish', 'email': 'abc@gmail.com'}

student = Student(**new_student)

print(student)
print(type(student))

student_dict = student.model_dump()                           # coverting pydantic object to dictionary
print(student_dict)

student_json = student.model_dump_json()                      # converting pydantic object to json format
print(student_json)
