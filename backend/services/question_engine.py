from config.gemini import model

def generate_question(level, role, company, previous_feedback=None):
    prompt = f"""
Generate a Level {level} interview question.

Role: {role}
Company: {company}

Focus:
Level 1: soft skills
Level 2: communication
Level 3: logical thinking
Level 4: role & company behavior

Previous feedback:
{previous_feedback}

Return ONLY the question.
"""
    return model.generate_content(prompt).text
