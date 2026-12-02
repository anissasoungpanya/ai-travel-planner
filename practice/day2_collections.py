from pprint import pprint
from collections import defaultdict
from backend.fixtures.sample_trip import trip

# return first stop's dict for a given day
def first_stop(trip, day_number):
    return trip["days"][day_number - 1]["itinerary"][0]["activity"]

# return name of the last stop on the last day
def last_stop(trip, day_number):
    last = len(trip["days"][day_number - 1]["itinerary"])
    return trip["days"][day_number - 1]["itinerary"][last - 1]["activity"]

# remaining budget of trip
def remaining_budget(trip):
    budget = trip["budget_usd"]
    trip_length = trip["trip_length"]
    activities = 0

    for day in range(trip_length):
        for itinerary in trip["days"][day]["itinerary"]:
            activities += itinerary["cost_estimate"]

    return budget - activities

# return names of every outdoor stop of the trip
def outdoor_stops(trip):
    stops = []
    trip_length = trip["trip_length"]

    for day in range(trip_length):
        for activity in trip["days"][day]["itinerary"]:
            if activity["outdoor"] is True:
                stops.append(activity["activity"])

    return stops

# return the number of outdoor stops for a specific day
def outdoor_stops_on_day(trip, day):
    stops_count = 0
    stops = {}

    for activity in trip["days"][day - 1]["itinerary"]:
        if activity["outdoor"] is True:
            stops_count += 1
            stops[stops_count] = activity["activity"]

    return stops

# return total cost per day
def cost_per_day(trip):
    trip_length = trip["trip_length"]
    cost = {}

    for day in range(trip_length):
        cur = 0
        for activity in trip["days"][day]["itinerary"]:
            cur += activity["cost_estimate"]

        cost[day + 1] = cur

    return cost

# return every area visited
def unique_areas(trip):
    areas = set()
    trip_length = trip["trip_length"]

    for day in range(trip_length):
        areas.add(trip["days"][day]["area"])

    return areas

# return which of the user's interests are covered by stops
def interests_covered(trip):
    num_interests = len(trip["interests"])
    trip_length = trip["trip_length"]

    interests = trip["interests"]
    seen = set()

    for day in range(trip_length):
        for activity in trip["days"][day]["itinerary"]:
            if activity["category"] in interests:
                seen.add(activity["category"])

    interests_covered = len(seen)

    print(f"{interests_covered} out of {num_interests} total interests covered")
    print(f"{seen}")

# user's interests not covered by an activity
def interests_missing(trip):
    trip_length = trip["trip_length"]
    interests = trip["interests"]
    num_interests = len(trip["interests"])

    for day in range(trip_length):
        for activity in trip["days"][day]["itinerary"]:
            if activity["category"] in interests:
                interests.remove(activity["category"])

    interests_not_covered = len(interests)
    print(f"{interests_not_covered} out of {num_interests} interests not covered:")
    print(f"{interests}")

# list each stop by category
def stops_by_category(trip):
    trip_length = trip["trip_length"]
    stop_category = defaultdict(list)

    for day in range(trip_length):
        for activity in trip["days"][day]["itinerary"]:
            category = activity["category"]
            activity = activity["activity"]
            stop_category[category].append(activity)

    return stop_category

# return the stop with the highest cost
def most_expensive_stop(trip):
    trip_length = trip["trip_length"]
    activity_cost_pair = {}

    for day in range(trip_length):
        for activity in trip["days"][day]["itinerary"]:
            activity_name = activity["activity"]
            activity_cost = activity["cost_estimate"]

            activity_cost_pair[activity_name] = activity_cost

    costs = activity_cost_pair.values()
    most_expensive = max(costs, key=int)
    result = []

    for key, val in activity_cost_pair.items():
        if val == most_expensive:
            result.append((key, val))

    print(f"The most expensive activity(s) is {result}")

# stops sorted by cost, cheapest first
def stops_sorted_by_cost(trip):
    trip_length = trip["trip_length"]
    activities = []

    for day in range(trip_length):
        for activity in trip["days"][day]["itinerary"]:
            activities.append((activity["activity"], activity["cost_estimate"]))

    activities.sort(key = lambda x:x[1])

    return activities

# return total cost for trip
def total_cost(trip):
    trip_length = trip["trip_length"]
    total = 0

    for day in range(trip_length):
        for activity in trip["days"][day]["itinerary"]:
            total += activity["cost_estimate"]

    return total

# append a stop to day, check updated total cost
def add_stop(trip, day_number, stop):
    prev_cost = total_cost(trip)
    trip["days"][day_number - 1]["itinerary"].append(stop)
    new_cost = total_cost(trip)

    print(f"Added stop: {stop} to day {day_number}")
    print(f"Total trip cost increased from {prev_cost} to {new_cost}")

# remove a stop from a day by activity name
def remove_stop(trip, day_number, name):
    trip_length = trip["trip_length"]
    if day_number > trip_length or day_number < trip_length:
        return "Please enter a valid trip day"

    day = trip["days"][day_number - 1]["itinerary"]
    day = [activity for activity in day if activity["activity"] != name]
    
    print(f"Activity {name} removed. Day {day_number} now has {len(day)} stops.")
    return

def main():
    new_stop = {
        "activity": "Rainbow Drive-In",
        "category": "food",
        "cost_estimate": 22,
        "coordinates": (21.2759, 157.8146),
        "outdoor": False,
        "description": "Grab a delicious, affordable lunch at the iconic Rainbow Drive-In!"

    }
    #print(f"{add_stop}")
    remove_stop(trip, 2, "Bogart's Cafe")

main()