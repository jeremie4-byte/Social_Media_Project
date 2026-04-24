# Import two tools from SQLAlchemy (a library that lets Python talk to databases):
# - DeclarativeBase: A base class you'll extend to define your database tables as Python classes
# - Session: Manages your conversations with the database (sending queries, saving changes, etc.)
from sqlalchemy import Column, Integer, String, Date, Text, TIMESTAMP, ForeignKey, CheckConstraint
from db import Base, engine

class Users(Base):
    __tablename__= 'users' #table name in mySQL 

    id = Column(Integer, autoincrement= True, primary_key= True)
    name = Column(String(255), nullable= False)
    email = Column(String(255), nullable= False, unique= True)
    username = Column(String(50), nullable= False, unique= True)
    phone = Column(String(15))
    birth_date = Column(Date)
    bio = Column(Text)
    profile_image = Column(String(255))
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())

class Posts(Base):
    __tablename__= 'posts'

    id = Column(Integer, autoincrement= True, primary_key= True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable= False)
    post_image = Column(String(255))
    content = Column(Text, nullable= False)
    location = Column(String(100))
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())

class Comments(Base):
    __tablename__= 'comments'

    id = Column(Integer, autoincrement= True, primary_key= True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable= False,)
    post_id = Column(Integer, ForeignKey('posts.id'), nullable= False)
    text_content = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())

class Follows(Base):
    __tablename__= 'follows'
    __table_args__= (
        CheckConstraint('user_id != following_id', name="prevent_self_following"), #Constraint that the user cant follow himself
    )

    user_id = Column(Integer, ForeignKey('users.id'), primary_key= True, nullable= False)
    following_id = Column(Integer, ForeignKey('users.id'), primary_key= True, nullable= False)

class PostLikes(Base):
    __tablename__= 'post_likes'

    user_id= Column(Integer, ForeignKey('users.id'), primary_key= True, nullable= False)
    post_id= Column(Integer, ForeignKey('posts.id'), primary_key= True, nullable= False)

class CommentLikes(Base):
    __tablename__= 'comment_likes'

    user_id= Column(Integer, ForeignKey('users.id'), primary_key= True, nullable= False)
    comment_id= Column(Integer, ForeignKey('comments.id'), primary_key= True, nullable= False)


Base.metadata.create_all(engine)





    
