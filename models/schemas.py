from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, List

class Geo(BaseModel):
    lat: str
    lng: str

class Address(BaseModel):
    street: str
    suite: str
    city: str
    zipcode: str
    geo: Geo

class Company(BaseModel):
    name: str
    catchPhrase: str
    bs: str

class User(BaseModel):
    id: int
    name: str
    username: str
    email: str
    address: Address
    phone: str
    website: str
    company: Company

class Post(BaseModel):
    id: int
    title: str
    body: str
    userId: Optional[int] = None