from pydantic import BaseModel, Field, computed_field, field_validator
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

# Required Request Fields
REQUIRED_REQUEST_FIELDS = (
    "destination",
    "trip_length",
    "budget_usd"
)

# Default values for Optional Request Fields
OPTIONAL_DEFAULTS = {
    "pace": "Moderate",
    "interests": {"beach", "food", "water_activity", "culture"},
    "transport": "rental_car"
}

# Allowed transport modes (how the traveler gets around)
# walking        - keep each day within one area
# public_transit - TheBus on Oahu; limited elsewhere
# rental_car     - can spread stops out; needed for most of Maui
# rideshare      - Uber/Lyft/taxis; fine for short hops, costly for long ones
TRANSPORT = {"walking", "public_transit", "rental_car", "rideshare"}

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

class TripRequest(BaseModel):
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

     # same as CATEGORIES
    interests: list[Literal["food", "shopping", "outdoors", "culture", "nightlife", 
                 "wellness", "water_activity", "beach"]] | None = None
    # same as PACE
    pace: Literal["Relaxed", "Moderate", "Packed"] | None = None
    # same as TRANSPORT
    transport: Literal["walking", "public_transit", "rental_car", "rideshare"] | None = None

    # Check for missing requirements in request
    def missing_vals(self) -> list:
        missing = []
        for field in REQUIRED_REQUEST_FIELDS:
            if getattr(self, field) is None:
                missing.append(field)

        return missing

class Trip:
    def __init__(self, request: "TripRequest", days: list["Day"]):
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
        request = TripRequest.from_dict(data["request"])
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

    r = TripRequest(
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

    print(Request(transport="helicopter").transport)


# main()