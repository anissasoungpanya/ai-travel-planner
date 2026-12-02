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

class Day:
    def __init__(self, day, area, itinerary: list["Activity"] | None = None):
        if day < 1:
            raise ValueError(f"Invalid day number {day!r}; day number must be greater than 0")
        self.day = day
        self.area = area
        self.itinerary = itinerary if itinerary is not None else []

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

    @staticmethod
    def daily_budget(cls, budget_usd, trip_length):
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
                return '$$$'

class Trip:
    def __init__(self, request: "Request", days: list["Day"]):
        self.request = request
        self.days = days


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