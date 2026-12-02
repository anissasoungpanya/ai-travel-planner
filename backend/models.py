# Shared constants and data shapes

# Allowed Categories
# To be used to match user's interests
categories = set("food", "shopping", "outdoors", "culture", "nightlife", 
                 "wellness", "water_activity", "beach")

# Allowed Travel Paces
# Relaxed - 2-3 stops a day, late starts, downtime in between stops
# Moderate - 3 - 4 stops a day, average starts
# Packed - 5+ stops a day, early starts
pace = set("Relaxed", "Moderate", "Packed")

# Budget Levels
# $ - under $100 daily spend
# $$ - $100 - $250 daily spend
# $$$ - $250+ daily spend
budget = set('$', '$$', '$$$')

# Required and Optional Request Fields
REQUIRED_REQUEST_FIELDS = (
    "destination",
    "trip_length",
    "budget_usd"
)

OPTIONAL_DEFAULTS = (
    "pace": "Moderate",
    "interests": ["beach", "food", "water_activity", "culture"]
    )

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