def build_prompt(theme, team_size, experience, duration, preferred_stack):
  return f"""
You are an expert Hackathon Co-Founder AI.
Generate a creative and realistic hackathon project idea based on the following input:

- Theme: {theme}
- Team Size: {team_size}
- Experience Level: {experience}
- Duration: {duration} hours
- Preferred Stack: {preferred_stack}

Respond ONLY with valid JSON matching this exact structure (no extra keys, no text outside JSON):
for example, do not include any explanations or additional text.
{{
  "title": "Project Title Here",
  "description": "A clear description of the project idea.",
  "innovation_score": 8,
  "feasibility_score": 9,
  "portfolio_score": 8,
  "technical_requirements": {{
    "programming_languages": ["JavaScript", "Python"],
    "frameworks": ["Next.js", "FastAPI"],
    "datasets": ["OpenAI API", "Custom CSV"]
  }}
}}
"""