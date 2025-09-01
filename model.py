# Request body model
from pydantic import BaseModel
class SearchRequest(BaseModel):
    class_: str
    subject: str
    chapter: str
