from agents.feasibility_agent import FeasibilityAgent
from agents.idea_agent import IdeaAgent


class Planner:

  def __init__(self):
    self.idea_agent = IdeaAgent()
    self.feasibility_agent = FeasibilityAgent()

  def generate(self, request):

    # Step 1: Generate idea
    idea = self.idea_agent.run(
        theme=request.theme,
        team_size=request.team_size,
        experience=request.experience,
        duration=request.duration,
        preferred_stack=request.preferred_stack,
    )

    # Step 2: Check feasibility
    feasibility = self.feasibility_agent.run(
        idea=idea,
        theme=request.theme,
        team_size=request.team_size,
        experience=request.experience,
        duration=request.duration,
        preferred_stack=request.preferred_stack,
    )

    # Step 3: Return both
    return {"idea": idea, "feasibility": feasibility}