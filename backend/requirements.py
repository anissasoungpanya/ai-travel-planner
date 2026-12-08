from backend.llm import call_llm_structured
from backend.models import TripRequest, OPTIONAL_DEFAULTS, TRANSPORT, CATEGORIES, PACE
import copy

# System prompt for LLM
SYSTEM_PROMPT = f"""
    You are the extractor for an AI Travel Planning agent. Your job is to extract trip requirements 
    from the provided user requests, do not plan the trip or suggest activities. 

    Field rules:
    - destination: the place they want to visit
    - trip_length: number of days, as an integer
    - budget_usd: total budget for the whole trip in US dollars, as a number with no "$" sign
    - interests: only values from this list: {sorted(CATEGORIES)}
        Map the user's words onto the closest value (e.g. "snorkeling" or "water sports" -> "water_activity")
        Leave out anything that matches nothing
    - pace: only one of: {sorted(PACE)}.
    - transport: only one of: {sorted(TRANSPORT)}.
        Map everyday phrases onto these values, for example:
        "renting a car", "we'll drive" -> "rental_car";
        "no car", "on foot" -> "walking";
        "the bus", "TheBus", "public transport" -> "public_transit";
        "Uber", "Lyft", "taxis" -> "rideshare".

    If the request doesn't give a value, use null. Never guess or invent a value.

    Respond with only the JSON object: no explanation and no markdown code fences. 
"""

# Follow-up questions to be asked in case of missing data
# Missing Field : Corresponding Follow-up question
QUESTIONS = {
    "destination": "Where would you like to travel to?",
    "trip_length": "How many days is your trip?",
    "budget_usd": "What's your total budget in USD?",
}

# --- Parse user's request to structured request ---
# Input: raw user request string
# Output: Request instance created from user's request
def parse_request(text):
    structured_request = call_llm_structured(SYSTEM_PROMPT, text, TripRequest)
    return structured_request

# --- Fill missing optional fields ---
# optional fields: pace, interests, transport
# use OPTIONAL_DEFAULTS defined in models.py
def apply_defaults(request):
    applied = {}
    for field, default in OPTIONAL_DEFAULTS.items():
        if getattr(request, field) is None:
            applied[field] = copy.deepcopy(default)

    return TripRequest.model_copy(update=applied), applied

# --- Checks user's Request for missing required fields ---
# Triggers follow up questions for any missing fields,
# returns empty list otherwise
def clarifying_questions(request):
    missing = TripRequest.missing_vals()
    if missing:
        return ask_questions(missing)
    else:
        return []

# --- Ask follow up questions for missing fields ---
# Input: list of missing field names
# dict of questions to missing field names
# Output: dict of missing field: filled value
def ask_questions(missing_fields):
    return [QUESTIONS.get(field, f"Can you tell me your {field}?") for field in missing_fields]