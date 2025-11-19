from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from db import Base

class User(Base):
    __tablename__="user"

    id=Column(Integer, primary_key=True, index=True)    
    name=Column(String(100), nullable=False)
    email=Column(String(100), unique=True, index=True, nullable=False)
    student_id=Column(String(100), unique=True, index=True, nullable=False)
    password=Column(String(100), nullable=False)
    rol_id=Column(Integer, ForeignKey("role.id") ,nullable=False)
    career_id=Column(Integer, ForeignKey("career.id") ,nullable=False)

    role=relationship("Role", back_populates="user")
    career=relationship("Career", back_populates="user")
    sessions=relationship("Sessions", back_populates="user")

class Career(Base):
    __tablename__='career'

    id=Column(Integer, primary_key=True, index=True)
    career_name=Column(String(100), nullable=False)

    user=relationship("User", back_populates="career")

class Role(Base):
    __tablename__='role'
    id=Column(Integer, primary_key=True, index=True)
    role_name=Column(String(100), nullable=False)

    user=relationship("User", back_populates="role")

class Sessions(Base):
    __tablename__='sessions'
    id=Column(Integer, primary_key=True, index=True)
    user_id=Column(Integer, ForeignKey("user.id") ,nullable=False)
    token=Column(Text, nullable=False)
    created_at=Column(DateTime, nullable=False)
    expires_at=Column(DateTime, nullable=False)

    user=relationship("User", back_populates="sessions")