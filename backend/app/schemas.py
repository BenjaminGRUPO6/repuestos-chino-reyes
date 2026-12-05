from datetime import datetime
from decimal import Decimal
from typing import Annotated, Literal
from pydantic import BaseModel, Field, StringConstraints, ConfigDict, model_validator, AwareDatetime

Short = Annotated[str, StringConstraints(strip_whitespace=True,min_length=1,max_length=100)]
Money = Annotated[Decimal, Field(ge=0,max_digits=12,decimal_places=2,allow_inf_nan=False)]
class Credentials(BaseModel):
    model_config=ConfigDict(extra='forbid')
    username: Annotated[str,StringConstraints(strip_whitespace=True,min_length=3,max_length=80,pattern=r'^[a-zA-Z0-9_.-]+$')]
    password: Annotated[str,StringConstraints(min_length=12,max_length=128)]

class ProductInput(BaseModel):
    model_config=ConfigDict(extra='forbid')
    code: Annotated[Short,Field(max_length=80)]
    name: Annotated[str,StringConstraints(strip_whitespace=True,min_length=1,max_length=200)]
    category: Short
    brand: str=Field(default='',max_length=100)
    description: str=Field(default='',max_length=4000)
    kind: Literal['Original','Alternativo']='Alternativo'
    state: Literal['draft','published','archived']='draft'
    available: bool=True
    price: Money
    cost: Money
    promo: Money=Decimal(0)
    promo_start: AwareDatetime|None=None
    promo_end: AwareDatetime|None=None
    photos: list[Annotated[str,StringConstraints(max_length=2048,pattern=r'^https://[^\s]+$')]]=Field(default_factory=list,max_length=10)
    vehicles: list[Short]=Field(default_factory=list,max_length=100)
    location: str=Field(default='',max_length=200)
    supplier: str=Field(default='',max_length=200)
    @model_validator(mode='after')
    def rules(self):
        self.code=self.code.casefold()
        if self.price<=0 or self.promo>=self.price: raise ValueError('Invalid prices')
        if self.promo_start and self.promo_end and self.promo_start>=self.promo_end: raise ValueError('Invalid promotion dates')
        if self.state=='published' and not(self.photos and self.vehicles and self.location.strip()): raise ValueError('Publication needs photo, vehicle and location')
        return self
