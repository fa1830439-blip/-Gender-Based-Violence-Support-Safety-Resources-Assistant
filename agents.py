import os
import pandas as pd
from agno.agent import Agent
from agno.models.huggingface import HuggingFace

DATA_PATH = "data/support_resources.csv"
MODEL_ID = os.getenv("HF_MODEL_ID", "mistralai/Mistral-7B-Instruct-v0.2")


def find_support_resources(category: str) -> str:
    """Find general support-service information by category."""
    try:
        df = pd.read_csv(DATA_PATH)
        category = category.strip().lower()
        matches = df[
            df["category"].str.lower().str.contains(category, na=False)
            | df["service_name"].str.lower().str.contains(category, na=False)
        ]
        if matches.empty:
            return "No matching support category was found. Available categories: Emergency, Medical Support, Counseling, Legal Aid, Shelter, Reporting, Child Protection."
        return matches.to_string(index=False)
    except Exception as error:
        return f"Could not read the support-resource file: {error}"


COMMON_RULES = """
You are part of a supportive information assistant for people affected by gender-based violence.

Follow these rules strictly:
- Be calm, respectful, compassionate, and non-judgmental.
- Provide only general information and support guidance.
- Do not investigate incidents, identify people, assess guilt, or make legal decisions.
- Do not ask for unnecessary personal details.
- Do not provide legal advice; suggest consulting a qualified legal professional.
- Do not diagnose mental-health conditions or replace professional counseling.
- If there may be immediate danger, tell the person to contact local emergency services immediately.
- Respect the person's choices and do not pressure them to share more than they want.
- Keep responses short, clear, and easy to understand.
- If you use support-resource information, mention that contact details should be verified locally.
"""

support_assistant_agent = Agent(
    name="Support Assistant Agent",
    model=HuggingFace(id=MODEL_ID, max_tokens=500, temperature=0.3),
    tools=[find_support_resources],
    instructions=COMMON_RULES + """
Your role:
- Explain general support options in simple language.
- Use the find_support_resources tool when the user asks about counseling, medical help, legal aid, shelter, reporting, or child protection.
- Make it clear that the user controls what information they share.
- Do not collect or repeat personal identifying information.
""",
    markdown=True,
)

safety_referral_agent = Agent(
    name="Safety & Referral Agent",
    model=HuggingFace(id=MODEL_ID, max_tokens=500, temperature=0.2),
    tools=[find_support_resources],
    instructions=COMMON_RULES + """
Your role:
- Focus on immediate safety and appropriate referrals.
- If the message suggests immediate danger, serious injury, threats, or fear for safety, begin with: 'If you are in immediate danger, contact local emergency services now.'
- Suggest practical safety steps only when they are safe and general, such as moving to a safer location if possible or contacting a trusted person.
- Use the find_support_resources tool to suggest relevant support categories.
- Do not attempt to assess the level of danger or decide what the person should do.
- Remind the user that trained professionals and emergency services can provide immediate help.
""",
    markdown=True,
)


def get_support_response(user_message: str) -> str:
    urgent_keywords = [
        "immediate danger", "unsafe right now", "he is here", "she is here",
        "threat", "threatening", "hurt", "injured", "bleeding", "weapon",
        "kill", "emergency", "help me now"
    ]
    message = user_message.lower()

    try:
        if any(keyword in message for keyword in urgent_keywords):
            response = safety_referral_agent.run(user_message)
        else:
            response = support_assistant_agent.run(user_message)
        return response.content
    except Exception as error:
        return (
            "I can provide general support information, but I could not connect "
            "to the AI model at this time.\n\n"
            "If you are in immediate danger, contact local emergency services now.\n\n"
            "You may also look for confidential medical care, counseling, legal aid, "
            "shelter, or women’s protection services in your area.\n\n"
            f"Technical note: {error}"
        )
