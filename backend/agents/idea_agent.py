import json
from prompts.idea_prompt import build_prompt

from services.groq import generate


class IdeaAgent:

  def run(self, theme, team_size, experience, duration, preferred_stack):
    prompt = build_prompt(
        theme=theme,
        team_size=team_size,
        experience=experience,
        duration=duration,
        preferred_stack=preferred_stack,
    )

    ai_response = generate(prompt)
    print("RAW RESPONSE FROM GROQ:", repr(ai_response))

    # Clean markdown code block backticks if present
    cleaned_response = ai_response.strip()
    if cleaned_response.startswith("```json"):
      cleaned_response = cleaned_response[7:]
    elif cleaned_response.startswith("```"):
      cleaned_response = cleaned_response[3:]

    if cleaned_response.endswith("```"):
      cleaned_response = cleaned_response[:-3]

    cleaned_response = cleaned_response.strip()

    return json.loads(cleaned_response)