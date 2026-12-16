from pydantic import BaseModel,Field


class User(BaseModel):
    id: int
    name: str=Field(min_length=1, max_length=50,description="User's full name",example=["John Doe",'Jane Smith'])
    age: int=Field(gt=0, lt=150)


user=User(id='1', name="John Doe", age='1130')

print(user)
