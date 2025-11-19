from pydantic import BaseModel

class LoginSchema(BaseModel):
    student_id:str
    password:str
    
class RegisterSchema(BaseModel):
    name:str
    email:str
    student_id:str
    rol_id:int
    career_id:int
    password:int
    