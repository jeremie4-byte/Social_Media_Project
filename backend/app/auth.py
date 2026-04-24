
# dentro de auth py definiremos todas las funcionaledades para hacer login en nuestra app


from jose import jwt, JWTError # uitlizamos json web tob
import os
from fastapi import Depends # We import fastAPI dependency injection tool. We let fastAPI pass it instead of doing it manually
from fastapi.security import OAuth2PasswordRequestForm # Pre-built fastapi class that knows how to read an emial and password from a form submission.  
from sqlalchemy.orm import Session, sessionmaker, declarative_base  #We import the active database session from sqlalchemy.orm
from sqlalchemy import create_engine
from collections.abc import Generator # Serves to import functions that use yield

from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone

from dotenv import load_dotenv 

load_dotenv()

# para poder hacer un login?
# que me hace falta?
# email ¬ passowrd --> NEVEr utuilizamos el email y la passowrd -> utilizmos token & hash
# hash = texto ecriptado con un tipo de algoritmo
# algoritmo = HS256 -> POrque es mas comun

# SECRET_KEY = Con un comando generaremos que va ser nuestra llave verificador

# Obtener los valores de las variables de entornos
SECRET_KEY = os.getenv("SECRET_KEY", "VjVZ_PC7FqEHPsy4YYJGRYMppibXqIHHaqdwh6qgCc0")
ALGORITH=os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_HOURS=int(os.getenv("ACCESS_TOKEN_EXPIRE_HOURS", "168"))


"""" 
SessionLocal= sessionmaker( #SessionLocal is an industry of sessions to work with the database
    bind=engine, #Links the session to the engine
    autoflush=False, #Doesn't send the changes automatically
    autocommit=False, #Doesn't commit automatically
    class_=Session, #Each session will be an instance of Session
)

"""


pwd_context = CryptContext(schemes=["bcrypt"]) #bcrypt is the standard. schemas= ["bcrypt"] para hashear cuando lo necesitamos.

def hash_password(password: str) -> str: # hash - encriptar -> Las contraseñas no las trabajamos NUNCa pero NUNCA con texto plano, siempre hasheadas:
    return pwd_context.hash(password)
    

def verify_password(password: str, password_hash: str) -> bool:
    return pwd_context(password, password_hash) #Verificamos que el hash y el password puesto son bien asociados y volvemos un booleano verdareo si todo ok y false si mal.
    

def create_aceess_token(user_id: int) -> tuple[str, int]: # devuelve el token + el tiempo en segundo que va a tardar en exirar
    # crear a jEW siguiente paso y definir el tiempo de expirar
    expire_time_token = timedelta(168) # este toke va aadurar 1 seamana
    # cuanto tiempo va a tardar expirar
    # 168
    # 16/04/2025: 19:25:03 00:02 UTC 
    expire_date = datetime.now(timezone.utc) + expire_time_token # calculate the exact expiration datetme

    # Si tu quieres generar token = user_id + tiempo expericion token
    # user_id
    # tiempode exceptio

    payload = {
        "sub": str(user_id),
        "exp": expire_date
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITH)
    # Cifrar el token con tu llave y tu algoritmo
    return token, int(expire_time_token.total_seconds())

def decode_access_token(token: str) -> int | None: 
     
    try:
        token = jwt.decode(token,SECRET_KEY, algortihm=ALGORITH)
        payload = token
        return payload["sub"]

    except (JWTError, ValueError):
        return None

def register(db, user)
    



    # user
    # password
    # -> Check if user and password match with some value -> Luego el sistema NO trabaja siempre con tu email y password
    # -> Creo un JWT y a partir 7 dias el token caduca
    # ey283828349239232n 3n2 nfdjfjdgnfennfjngjdgbed23829823293
    # Ese token -> Contienue toda la info de usuario 
    # este encrytado para un algortmo HS256

