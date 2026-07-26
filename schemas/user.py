from pydantic import BaseModel,ConfigDict
from pydantic import Field


class UserCreate(BaseModel):

    username:str

    password:str


class UserLogin(BaseModel):

    username:str

    password:str


class UserResponse(BaseModel):

    id:int

    username:str

    role: str

    model_config = ConfigDict(
        from_attributes=True
    )


class UserRoleUpdate(BaseModel):

    role:str