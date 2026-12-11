from pydantic import BaseModel, Field
from typing import Annotated


class UserSchema(BaseModel):

    name: Annotated[str, Field(description="Name of the user")]
    username: Annotated[str, Field(description="UserName of the user")]
    password: Annotated[str, Field(description="Password of the user")]
    email: Annotated[str, Field(description="Email of the user")]


class UserResponseSchema(BaseModel):

    id: Annotated[int, Field(description="ID of the user")]
    name: Annotated[str, Field(description="Name of the user")]
    username: Annotated[str, Field(description="UserName of the user")]
    email: Annotated[str, Field(description="Email of the user")]


class loginSchema(BaseModel):
    username: Annotated[str, Field(description="UserName of the user")]
    password: Annotated[str, Field(description="Password of the user")]
