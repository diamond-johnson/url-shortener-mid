from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import List

class URLBase(BaseModel):
    original_url: HttpUrl

class URLCreate(URLBase):
    pass

class URLInfo(URLBase):
    short_code: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class URLResponse(BaseModel):
    status: str
    data: URLInfo

class URLListResponse(BaseModel):
    status: str
    data: List[URLInfo]