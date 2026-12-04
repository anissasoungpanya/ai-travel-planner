from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated
# Shared constants and data shapes

# Allowed Categories
# To be used to match user's interests
CATEGORIES = {"food", "shopping", "outdoors", "culture", "nightlife", 
                 "wellness", "water_activity", "beach"}

# Allowed Travel Paces
# Relaxed - 2-3 stops a day, late starts, downtime in between stops
# Moderate - 3 - 4 stops a day, average starts
# Packed - 5+ stops a day, early starts
PACE = {"Relaxed", "Moderate", "Packed"}

# Budget Levels
# $ - under $100 daily spend
# $$ - $100 - $250 daily spend
# $$$ - $250+ daily spend
BUDGET_LEVELS = {'$' : (0, 100), 
                 '$$' : (100, 250),
                 '$$$': (250, None)}

# Required and Optional Request Fields
REQUIRED_REQUEST_FIELDS = (
    "destination",
    "trip_length",
    "budget_usd"
)

OPTIONAL_DEFAULTS = {
    "pace": "Moderate",
    "interests": {"beach", "food", "water_activity", "culture"}
}

# Sample shape of a user request, day and activity (stop)
# trip = {"request: ...", "days: [day, day, ...]"}
#
# ---- REQUEST ----
# destination       str             required        
# trip_length       int             required        given in number of days
# budget_usd        int             required        given in USD
# interests         set[str]        optional        default = ["beach", "food", "water_activity", "culture"]
# pace              str             optional        default = Moderate
#
# ---- DAY ----
# (one dict per entry in trip["days"])
# day               int             required        number day of trip (1, 2, 3, ...)
# area              str             required        area activities are geographically located near/in
# itinerary         list[dict]      required        activities per day listed in order
#
# --- Activity ---- 
# (one dict per entry in day["itinerary"])
# activity          str             required        name of activity, e.g. Island Vintage Cafe, Diamond Head Hike, etc.
# category          str             required        category from set of allowed categories, used to match user's interests
# cost_estimate     int             required        cost estimate of activity
# coordinates       tuple(float)    required        location coordinates, used for geo when planning nearby activities
# outdoor           boolean         required        is activity outdoor or indoor
# description       str             required        describes activity/ displayed to user

class Activity:
    def __init__(self, name, category, cost_estimate, coordinates, outdoor, description):
        self.name = name
        if category not in CATEGORIES:
            raise ValueError(f"Invalid category {category!r}; must be one of {sorted(CATEGORIES)}")
        self.category = category
        self.cost_estimate = cost_estimate
        self.coordinates = coordinates
        self.outdoor = outdoor
        self.description = description

    def to_dict(self):
        activity_dict = {
            "name": self.name,
            "category": self.category,
            "cost_estimate": self.cost_estimate,
            "coordinates": self.coordinates,
            "outdoor": self.outdoor,
            "description": self.description
        }
        return activity_dict

    @classmethod
    def from_dict(cls, data):
        name = data["name"]
        category = data["category"]
        cost_estimate = data["cost_estimate"]
        coordinates = tuple(data["coordinates"])
        outdoor = data["outdoor"]
        description = data["description"]

        return cls(name=name, category=category, cost_estimate=cost_estimate, 
                   coordinates=coordinates, outdoor=outdoor, description=description)

class Day:
    def __init__(self, day, area, itinerary: list["Activity"] | None = None):
        if day < 1:
            raise ValueError(f"Invalid day number {day!r}; day number must be greater than 0")
        self.day = day
        self.area = area
        self.itinerary = itinerary if itinerary is not None else []

    # Turns instance into dict 
    def to_dict(self):
        itin = []
        for item in self.itinerary:
            itin.append(item.to_dict())
        day_dict = {
            "day": self.day,
            "area": self.area,
            "itinerary": itin
        }

        return day_dict

    # Returns instance from dict
    @classmethod
    def from_dict(cls, data):
        day = data["day"]
        area = data["area"]
        itinerary = []
        for item in data["itinerary"]:
            i = Activity.from_dict(item)
            itinerary.append(i)

        return cls(day=day, area=area, itinerary=itinerary)

class Request(BaseModel):
    destination: str | None = None
    trip_length: Annotated[int, Field(gt=0)] | None = None
    budget_usd:  Annotated[int, Field(ge=0)] | None = None

    @computed_field
    @property
    def budget_level(self) -> str | None:
        if self.budget_usd is not None and self.trip_length is not None:
            daily_budget = self.budget_usd/self.trip_length
            for level, (low, high) in BUDGET_LEVELS.items():
                if daily_budget >= low and (high is None or daily_budget < high):
                    return level
            return None

    interests: list[Literal["food", "shopping", "outdoors", "culture", "nightlife", 
                 "wellness", "water_activity", "beach"]] | None = None
    # same as CATEGORIES
    pace: Literal["Relaxed", "Moderate", "Packed"] | None = None
    # same as PACE

"""
class Request:
    def __init__(self, destination, trip_length, budget_usd, interests=None, pace=None):
        dailyBudget = self.daily_budget(budget_usd, trip_length)

        self.destination = destination
        self.trip_length = trip_length
        self.budget_usd = budget_usd
        self.budget_level = Request.set_budget(dailyBudget)
        if interests is None:
            self.interests = OPTIONAL_DEFAULTS["interests"]
        else:
            self.interests = interests
        if pace is None:
            self.pace = OPTIONAL_DEFAULTS["pace"]
        else:
            if pace not in PACE:
                raise ValueError(f"Invalid pace: {pace!r}, must be one of {sorted(PACE)}")
            self.pace = pace

    # Turns Request instance into a dict
    def to_dict(self):
        req_dict = {
            "destination": self.destination,
            "trip_length": self.trip_length,
            "budget_usd": self.budget_usd,
            "interests": self.interests,
            "pace": self.pace
        }
        return req_dict

    # Turns dict into Request instance
    @classmethod
    def from_dict(cls, data):
        dest = data["destination"]
        trip_length = data["trip_length"]
        budget = data["budget_usd"]
        interests = set(data["interests"])
        pace = data["pace"]

        return cls(destination=dest, trip_length=trip_length, budget_usd=budget, interests=interests, pace=pace)

    @staticmethod
    def daily_budget(budget_usd, trip_length):
        if trip_length < 1:
            raise ZeroDivisionError
        else:
            return budget_usd / trip_length

    @staticmethod
    def set_budget(budget_usd):
            low, high = BUDGET_LEVELS['$$']
            if budget_usd < low:
                return '$'
            elif low <= budget_usd < high:
                return '$$'
            else:
                return '$$$'"""

class Trip:
    def __init__(self, request: "Request", days: list["Day"]):
        self.request = request
        self.days = days

    # Returns dict from Trip instance
    def to_dict(self):
        request = self.request.to_dict()
        days_list = []
        for day in self.days:
            days_list.append(day.to_dict())
        trip_dict = {
            "request": request,
            "days": days_list
        }

        return trip_dict

    # Returns Trip instance from dict
    @classmethod
    def from_dict(cls, data):
        request = Request.from_dict(data["request"])
        days = data["days"]
        days_list = []
        for day in days:
            days_list.append(Day.from_dict(day))

        return cls(request=request, days=days_list)

def main():
    a = Activity(
        name="Island Vintage Cafe",
        category="food",
        cost_estimate=10,
        coordinates=(21.2782, -157.8285),
        outdoor=False,
        description="Grab delicious coffee at Honolulu's well-known Island Vintage Cafe!")

    d = [Day(
        day=1, 
        area="Waikiki",
        itinerary=[a]
    )]

    r = Request(
        destination="Honolulu",
        trip_length=2,
        budget_usd=700,
        interests={"food", "shopping", "culture"},
        pace="Relaxed"
    )

    t = Trip(
        request=r,
        days=d
    )

    # t2 = Trip.from_dict(t.to_dict())
    #r2 = r.to_dict()
    #print(r2["destination"])

    #print(t2.to_dict() == t.to_dict())

# main()