from backend.requirements import parse_request, clarifying_questions, apply_defaults
from backend.destinations import dest_tips
from backend.places import search_places
from backend.geo import group_places
from backend.itinerary import build_itinerary
from pprint import pprint

# Calls the modules in order

# --- Plan Trip ---
# Input: request text
# Output: trip dict with "request", "days", and itinerary for each day
def plan_trip(request_text):
    request = parse_request(request_text)
    filled_request, assumed = apply_defaults(request)

    questions = clarifying_questions(filled_request)
    if questions:
        return {
            "status": "needs_info",
            "questions": questions,
            "assumed": assumed,
            "request": filled_request.model_dump()
        }
    else:
        return {
            "status": "ok",
            "request": filled_request.model_dump(),
            "assumed": assumed
        }

    # tips = dest_tips(request["destination"], request["interests"])
    # places = search_places(request["destination"])
    # grouped_places = group_places(places)
    # trip = build_itinerary(request, grouped_places, tips)

    #return trip

def main():
    request_text = input("Where would you like to travel to? ")
    request_trip = plan_trip(request_text)

    while request_trip["status"] == "needs_info":
        for question in request_trip["questions"]:
            answer = input(question + " ")
            request_text += f" {question} {answer}"

        request_trip = plan_trip(request_text)

    for field, value in request_trip.get("assumed", {}).items():
        print(f"Assumed {field}: {value} (you can change this)")

    pprint(request_trip)

    
    # print(f"Here is your trip outline! {trip}")

if __name__ == "__main__":
    main()


