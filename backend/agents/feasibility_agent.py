import json
from prompts.feasibility_prompt import build_prompt

from services.groq import generate


class FeasibilityAgent:

  def run(
      self, idea, theme, team_size, experience, duration, preferred_stack
  ):

    prompt = build_prompt(
       
        theme=theme,
        team_size=team_size,
        experience=experience,
        duration=duration,
        preferred_stack=preferred_stack,
    )

    response = generate(prompt)

    cleaned_response = response.strip()
    if cleaned_response.startswith("```json"):
      cleaned_response = cleaned_response[7:]
    elif cleaned_response.startswith("```"):
      cleaned_response = cleaned_response[3:]

    if cleaned_response.endswith("```"):
      cleaned_response = cleaned_response[:-3]

    cleaned_response = cleaned_response.strip()

    return json.loads(cleaned_response)