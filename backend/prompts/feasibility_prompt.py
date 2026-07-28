def build_prompt(
    theme,
    team_size,
    experience,
    duration,
    preferred_stack
):

    return f"""
You are an experienced Hackathon Mentor.

Analyze whether the following project is realistic.

Project Idea:
{theme}

Team Information:
- Team Size: {team_size}
- Experience Level: {experience}
- Hackathon Duration: {duration} hours
- Preferred Tech Stack: {preferred_stack}

Evaluate:

1. Can this team realistically complete it?
2. Is the tech stack suitable?
3. What are the biggest risks?
4. Which features should be removed if time is limited?
5. Give practical suggestions to maximize the chance of finishing.

Respond ONLY as valid JSON.
for example, do not include any explanations or additional text.
{{
  "verdict": "",
  "difficulty": "",
  "estimated_completion": "",
  "warnings": [],
  "suggestions": []
}}
"""