from datetime import datetime, timedelta
import jwt

def create_token(data:dict):
    to_encode=data.copy()
    expire=datetime.utcnow()+timedelta(minutes=30)
    to_encode.update({"exp": expire})
    token:str=jwt.encode(to_encode, key='MISECRET', algorithm='HS256')
    return token

def validate_token(token:str)->dict:    
    data:dict=jwt.decode(token, key='MISECRET', algorithms=['HS256'])
    return data