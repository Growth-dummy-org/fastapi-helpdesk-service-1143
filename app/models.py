from pydantic import BaseModel


class Helpdesk(BaseModel):
    id: int
    name: str
    done: bool = False
    rating: str | None = None
