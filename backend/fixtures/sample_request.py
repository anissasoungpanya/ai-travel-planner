# --- Example user request ---
example_request = "Plan me a 3-day trip to Honolulu, my budget is $250 a day and I want a relaxed itinerary. I like trying new food and going shopping."


# --- Request dict ---
# (Example expected structure produced by extractor)
# 
expected_request = {
   "destination": "Honolulu",
    "trip_length": 3,
    "budget_usd": '$$',
    "interests": ["food", "shopping"],
    "pace": "Relaxed"
 }


# --- Vague Example Prompt ---
vague_request = "I am going to Maui for 5 days. Plan my itinerary."


# --- Follow Up Questions ---
# (Expected follow up questions agent should ask user, in friendly tone)
# If user says no to questions on optional fields (interests, pace) use default values
expected_follow_up = [
    "What is your budget for the trip?",
    "Do you have an specific interests/activities you want me to consider?",
    "Do you have a preference for the pace of your itinerary? i.e. relaxed, moderate, packed",
]
