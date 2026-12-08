TRIPS = {}
next_id = 1

# stores trip and returns new ID
def save_trip(trip):
    global next_id
    trip_id = next_id
    TRIPS[trip_id] = {"id": trip_id, **trip}
    next_id += 1
    return trip_id

# returns the trip, None if not found
def get_trip(trip_id):
    try:
        return TRIPS[trip_id]
    except:
        return None

# returns all stored trips
def list_trips():
    return list(TRIPS.values())