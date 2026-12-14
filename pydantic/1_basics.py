from pydantic import BaseModel,Field, field_validator ,EmailStr
from datetime import datetime
from typing import List, Optional,Annotated

class User(BaseModel):
    id: Annotated[int,Field(gt=2,description="id must be in the integer",strict=True,examples=(3,4,5))]
    name: str
    email:EmailStr 
    signup_ts:Optional[Annotated[datetime, Field()]]=None
    friends: List[int] = []

    @field_validator("email")
    @classmethod
    def validate_email_domain(cls, value: EmailStr) -> EmailStr:
        valid_domains = {"hdfc.com", "icic.com"}
        domain = value.rsplit("@", 1)[-1].casefold()
        if domain not in valid_domains:
            raise ValueError("email must use hdfc.com or icic.com")
        return value
    @field_validator('name')
    @classmethod
    def name_validator(cls,name:str)->str:
        return name.upper()


def user_details(user:User):

    print(user.id)
    print(user.email)
    print(user.name)
    print(user.signup_ts)
    print(user.friends)

user_info={"id":3,"email":"sathvik@icic.com","name":"sathvik","friends":[1,2,3]}

user_details(User(**user_info))