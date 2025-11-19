from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.security import HTTPBearer
from user_jwt import create_token, validate_token
from datetime import datetime, timedelta
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session
from db import SessionLocal
# Lo de la base de datos

# IMportamos el modelo que usaremos para insertar
from models import User, Sessions, Career, Role

# Del archivo jwt.py vamos a obtener la funcion
from user_jwt import create_token

# Del archivo schemas vamos a importar los modelos de pydantic del LOgin
from schemas import LoginSchema, RegisterSchema 

app=FastAPI(
    title="API",
    description="Primero microservicio de login en la app de Trabajo Colaborativo",
    version="1.0.0",
)

# Vamos a colocar los origenes permitidos para que no salga el error de los cors :) jeje
origins=[
    'http://localhost:5173',
    'http://localhost:3000',
    "http://127.0.0.1:5173",
    "*"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Dependencia para obtener la sesion
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Middleware para el json web token 
class BearerJWT(HTTPBearer):    
    async def __call__(self, request: Request):
        auth=await super().__call__(request)

        try:
            data=validate_token(auth.credentials)
        except Exception:
            raise HTTPException(status_code=403, detail='Token invalido o expirado')

        db=SessionLocal()
        try:
            user=db.query(User).filter(User.email==data.get("email")).first()
        finally:
            db.close()

        if not user:
            raise HTTPException(status_code=403, detail='Usuario no encontrado')
        return user



@app.post("/register")
def create_user(credentials:RegisterSchema, db:Session=Depends(get_db)):
    new_user=User(
        name=credentials.name,
        email=credentials.email,
        student_id=credentials.student_id,
        password=credentials.password,
        rol_id=credentials.rol_id,
        career_id=credentials.career_id,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/roles")
def get_roles(db: Session = Depends(get_db)):
    roles = db.query(Role).all()
    return roles

@app.get("/careers")
def get_careers(db: Session = Depends(get_db)):
    careers = db.query(Career).all()
    return careers

@app.post('/login', tags=['authentication'])
def login(credentials: LoginSchema, db: Session=Depends(get_db)):
    user=db.query(User).filter(User.student_id==credentials.student_id).first()

    if not user:
        raise HTTPException(status_code=403, detail='Correo no registrado')
    
    if user.password != credentials.password:
        raise HTTPException(status_code=403, detail='Password incorrecto')
    

    token=create_token({
        "sub":user.student_id,
        "email":user.email})
    
    print(token)

    # Vamo a guardar la session en la databae
    expire = datetime.utcnow() + timedelta(minutes=30)
    new_session=Sessions(
        user_id=user.id,
        token=token,
        expires_at=expire,
        created_at=datetime.utcnow()
    )

    db.add(new_session)
    db.commit()

    return token

@app.get('/')

@app.get('/me', tags=['users'])
def get_me(user:User=Depends(BearerJWT())):
    return{
        "id": user.id,
        "name": user.name,
        "email":user.email,
        "student_id":user.student_id,
        "rol_id": user.rol_id,
        "career_id": user.career_id
    }


@app.get('/real', tags=['api'])
def lol(user:User=Depends(BearerJWT())):
    return {"message": f"Hola {user.name}"}
