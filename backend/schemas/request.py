from pydantic import BaseModel

class HackathonRequest(BaseModel):
    team_size: int
    theme: str
    experience: str
    duration: int
    preferred_stack: str