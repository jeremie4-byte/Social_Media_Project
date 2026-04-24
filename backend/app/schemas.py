# Schemas is the groundworks of data being sent back and forth between backend and frontend

# RegisterRequest -> email, password, name, phoen, profile_imange, bio



# LoginRequest -> Email and Password

# 
from datetime import datetime, date
from typing import *
from pydantic import *

class RegisterRequest(BaseModel): #front end sends inputed fields to backend

    email: EmailStr
    password: str = Field(..., min_length=6, max_length=20)
    username: str = Field(..., min_length=3, max_length=20)
    name: str = Field(..., min_length=2, max_length=30)
    phone: Optional[str] = Field(default=None, max_length=20)
    profile_image: Optional[str] = Field(default=None, max_length=255)
    bio: Optional[str]= None
    birth_date: date #date like mySQL table

class LoginRequest(BaseModel):

    email: EmailStr
    password: str= Field(..., min_length= 6, max_length= 20)

class UserResponse(BaseModel): #The filter that backend sends back to the front end to display. therefore password and phone SHOULD NOT BE INCLUDED

    email: EmailStr
    username: str = Field(...,min_length=3, max_length= 20)
    name: str = Field(..., min_length=2, max_length= 30)
    profile_image: Optional[str] = Field(default= None, max_length= 255)
    bio: Optional[str] = None

class AuthResponse(BaseModel): #schema for creating a user token which is made up of a JWT and UserResponse info

    access_token: str  # The actual token string
    token_type: str # Defines the type of token
    expires_in: Optional[int] = None # Expiration info is not included in the response but does expire
    user_response: UserResponse #references the UserResponse class to gain access to its info

class PostCreateRequest(BaseModel): #id and user_id from MySQL not included because not ever sent by frontend, only generated in mySQL

    post_image: Optional[str] = Field(default= None, max_length= 255)
    content: str
    location: Optional[str] = Field(default= None, max_length= 100 )

class CommentCreateRequest(BaseModel):

    text_content: str 
    comment_image: Optional[str] = Field(default= None, max_length= 255)

class DeletePostRequest(BaseModel): #Once the post is created, we only need the main id key in order to delete the post
    id: int

class DeleteCommentRequest(BaseModel): #Once the comment is created, we only need the main id key in order to delete the post
    id: int

class DeleteUserRequest(BaseModel):
    id: int

class SettingUpdateRequest(BaseModel): # All Optional and default= None so that frontend only sends the fields that actually changed

    email: Optional[EmailStr] = None
    password: Optional[str] = Field(default= None, min_length= 6, max_length= 20)
    username: Optional[str] = Field(default= None, min_length= 3, max_length= 20)
    name: Optional[str] = Field(default= None, min_length= 2, max_length= 30)
    phone: Optional[str] = Field(default=None, max_length=20)
    profile_image: Optional[str] = Field(default=None, max_length=255)
    bio: Optional[str]= None
    birth_date: Optional[date] = None

class CommentUserResponse(BaseModel): # What the backend sends to the front end to display so we want, the user who posted, the text_content, the image (if any) and the time the comment was created
    user_id: int
    text_content: str
    comment_image: Optional[str] = Field(default= None, max_length= 255)
    created_at: date

class PostResponse (BaseModel):
    user_id: int
    content: str
    post_image: Optional[str] = Field(default= None, max_length= 255)
    location: Optional[str] = Field(default= None, max_length= 100)
    created_at: datetime # for current_timestamp in mySQL

class ProfileResponse (BaseModel):

    username: str = Field(..., min_length = 2, max_length= 20)
    name: str = Field(..., min_length= 2, max_length= 30)
    profile_image: Optional[str] = Field(default=None, max_length=255)
    bio: Optional[str]= None
    




    
  

# RegisterRequest -> Petición que envia al frontend al backend para solicittar registrarse DONE
# LoginRequest -> Petición que envia el frontend al backend para hcer login DONE

# UserResponse -> El modelo de datos cuadn devolvamos un usuario dentro del frontend
# AuthReponse -> El metodo que devolver los datos del token

# PostCreateRequest -> Todo el modelo de datos para definir que es un post y que hace para crearlo
# CommentCreateRquest -> Too lo necesariopara crear un comentarios
# DeletePostRequest
# SettingsUpdateRequest
# CommentUserResponse -> Modelo de datos que defina que es un comentario
# PostResponse -> Modelo de datos de cuando obtengamos los posts de la plataforma
# ProfileResponse - Model of a profile