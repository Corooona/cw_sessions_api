from pydantic import BaseModel

class LoginSchema(BaseModel):
    student_id:str
    password:str