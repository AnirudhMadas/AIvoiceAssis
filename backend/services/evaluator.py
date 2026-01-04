from config.gemini import model

def evaluate_answer(question, answer, level, role, company):
    prompt = f"""
You are an AI interview evaluator.

Question: {question}
Candidate Answer: {answer}

Interview Level: {level}
Role: {role}
Company: {company}

Evaluate on:
1. Correctness (0-10)
2. Communication clarity (0-10)
3. Confidence (0-10)
4. Should ask follow-up? (yes/no)

Return JSON only.
"""

    response = model.generate_content(prompt)
    return response.text
