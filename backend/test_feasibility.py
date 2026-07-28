from agents.feasibility_agent import FeasibilityAgent

agent = FeasibilityAgent()

idea = {
    "title": "Virtual Wardrobe",
    "description": "Users upload clothes and AI recommends outfits."
}

print(
    agent.run(
        idea,
        3,              # team_size
        "Beginner",     # experience
        24,             # duration
        "React"         # preferred stack
    )
)