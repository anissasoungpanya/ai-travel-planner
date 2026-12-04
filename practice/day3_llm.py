from backend.llm import call_llm, call_llm_structured
from backend.fixtures.sample_request import example_request, vague_request
from backend.models import CATEGORIES, PACE, Request
from pprint import pprint
import json

SYSTEM_PROMPT = f"""
    You are the extractor for an AI Travel Planning agent. Your job is to extract trip requirements 
    from the provided user requests, do not plan the trip or suggest activities. 

    Return a JSON object with exactly these keys:

    <format>
    {{
        "destination": string,
        "trip_length": integer,
        "budget_usd": number,
        "interests": array of strings,
        "pace": string
    }}
    </format>

    Field rules:
    - destination: the place they want to visit
    - trip_length: number of days, as an integer
    - budget_usd: total budget for the whole trip in US dollars, as a number with no "$" sign
    - interests: only values from this list: {sorted(CATEGORIES)}
        Map the user's words onto the closest value (e.g. "snorkeling" or "water sports" -> "water_activity")
        Leave out anything that matches nothing
    - pace: only one of: {sorted(PACE)}.

    If the request doesn't give a value, use null. Never guess or invent a value.

    Respond with only the JSON object: no explanation and no markdown code fences. 
"""

USER_REQUEST = """
    I am going on a 5 day trip to Hawaii. My budget is $500.00. I want a relaxed schedule and like skydiving and snorkeling.
"""

if __name__ == "__main__":
    response = call_llm_structured(SYSTEM_PROMPT, USER_REQUEST, Request)
    print(f"Reply: {response}")