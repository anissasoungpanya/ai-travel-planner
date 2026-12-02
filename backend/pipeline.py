from requirements import parse_request, check_request, ask_questions
from destinations import dest_tips
from places import search_places
from geo import group_places
from itinerary import build_itinerary

# Calls the modules in order

# --- Plan Trip ---
# Input: request text
# Output: trip dict with "request", "days", and itinerary for each day
def plan_trip(request_text):
    request = parse_request(request_text)
    missing_fields = check_request(request)
    if missing_fields:
        return {"status": "needs_info", "questions": ask_questions(missing_fields)}

    tips = dest_tips(request["destination"], request["interests"])
    places = search_places(request["destination"])
    grouped_places = group_places(places)
    trip = build_itinerary(request, grouped_places, tips)

    return trip

def main():
    request_text = input("Where would you like to travel to?")
    trip = plan_trip(request_text)
    print(f"Here is your trip outline! {trip}")

if __name__ == "__main__":
    main()


