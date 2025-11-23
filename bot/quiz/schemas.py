from pydantic import BaseModel


class ResultDTO(BaseModel):
    text: str
    is_last: bool