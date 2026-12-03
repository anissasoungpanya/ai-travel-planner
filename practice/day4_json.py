import json
import copy
from backend.fixtures.sample_trip import trip
from pathlib import Path
from pprint import pprint
from backend.models import Trip
from pprint import pprint

# trip_dict = copy.deepcopy(trip)

# trip_dict["interests"] = sorted(list(trip["interests"]))

# Path('data').mkdir(exist_ok=True)

# with open('data/sample_trip.json', 'w') as f:
#     json.dump(trip_dict, f, indent=2)

#with open('data/sample_trip.json') as f:
#    new_data = json.load(f)

def restore_types(trip_dict):
    trip_dict["interests"] = set(trip_dict["interests"])

    for day in trip_dict["days"]:
        for activity in day["itinerary"]:
            coords = activity.get("coordinates")
            if coords is not None:
                activity["coordinates"] = tuple(coords)

    return trip_dict

def load_trip(path):
    try:
        with open(path) as f:
            data= json.load(f)
            loaded_trip = Trip.from_dict(data)

        return loaded_trip
    except FileNotFoundError:
        print(f"Error: File {path} not found")
    except json.JSONDecodeError as e:
        print(f"Error: {e.msg} at line {e.lineno}")
    except KeyError as e:
        print(f"Error: required key {e.args[0]!r} not found in {path}")
    except ValueError as e:
        print(f"Error: Invalid data in {path}: {e}")

PATH = "data/bad/wrong_type.json"

trip_dict = copy.deepcopy(trip)

trip_dict["request"]["interests"] = sorted(list(trip["request"]["interests"]))

#with open(PATH, 'w') as f:
    #json.dump(trip_dict, f, indent=2)

loaded_trip = load_trip(PATH)
print(type(loaded_trip))
pprint(loaded_trip.to_dict())
