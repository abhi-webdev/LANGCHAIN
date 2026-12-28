from pydantic import BaseModel, EmailStr
from  typing import Optional
class Student(BaseModel):
    name: str
    age: Optional[int] = None
    email: Optional[EmailStr] = 'abc@gmail.com'


new_student = {'name': 'Abhimanyu', 'age': '22', 'email': 'abhi@gmail.com'}

student = Student(**new_student)

student_json = student.model_dump_json()

print(student)
print(type(student))

print(student_json)