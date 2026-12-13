from pydantic import BaseModel, Field, ConfigDict



class Business(BaseModel):
    name : str = Field(min_length=3, max_length=150)
    address : str = Field(min_length=3, max_length=255)
    phone : str = Field(min_length=5, max_length=30)


class BusinessResponse(BaseModel):
    id: int
    name : str 
    address : str
    phone : str
    owner_id : int

    model_config = ConfigDict(from_attributes=True)
    