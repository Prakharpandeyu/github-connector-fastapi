from pydantic import BaseModel

class IssueRequest(BaseModel):
    title: str
    body: str
