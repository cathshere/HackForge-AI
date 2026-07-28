from pydantic import BaseModel
from typing import List
from pydantic import BaseModel
from typing import List


class TechnicalRequirements(BaseModel):
    programming_languages: List[str]
    frameworks: List[str]
    datasets: List[str]



class Idea(BaseModel):
    title: str
    innovation_score: float
    feasibility_score: float
    portfolio_score: float
    description: str
    technical_requirements: TechnicalRequirements
  

class Feasibility(BaseModel):
    verdict: str
    warnings: List[str]


class Role(BaseModel):
    member: str
    role: str


class MVP(BaseModel):
    must_have: List[str]
    should_have: List[str]
    if_time_permits: List[str]


class Timeline(BaseModel):
    phase: str
    task: str


class Pitch(BaseModel):
    problem: str
    solution: str
    demo: str


class GeneratePlanResponse(BaseModel):
    idea: Idea
    feasibility: Feasibility
    roles: List[Role]
    mvp: MVP
    timeline: List[Timeline]
    pitch: Pitch