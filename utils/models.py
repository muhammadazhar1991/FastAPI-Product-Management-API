
import pydantic
from pydantic import BaseModel              #pydantic usually for data validation 

class Products(BaseModel):  #with base model no constructor __init__ function needed
    id : int
    name : str
    description : str
    price : int
    quantity : int
    
    """def __init__(self, id:int, name:str, description:str, quantity:int):
        self.id=id
        self.name=name
        self.description=description
        self.quantity=quantity"""
