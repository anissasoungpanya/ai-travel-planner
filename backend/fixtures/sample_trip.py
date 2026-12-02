# Trip Details/Request
trip = {
    "destination": "Honolulu",
    "trip_length": 2,
    "budget_usd": 700,
    "interests": {"food", "shopping", "culture"},
    "pace": "relaxed",
    "days": [
        {
            "day": 1,
            "area": "Waikiki",
            "itinerary": [
                {
                    "activity": "Island Vintage Cafe",
                    "category": "food",
                    "cost_estimate": 10,
                    "coordinates": (21.2782, -157.8285),
                    "outdoor": False,
                    "description": "Grab delicious coffee at Honolulu's well-known Island Vintage Cafe!"
                },
                {
                    "activity": "waikiki downtown shopping",
                    "category": "shopping",
                    "cost_estimate": 100,
                    "coordinates": (21.2781, -157.8278),
                    "outdoor": True,
                    "description": "Check out the shops on Waikiki's famous downtown shopping street, Kalalkaua Avenua!"    
                }
            ]
        },
        {
            "day": 2,
            "area": "Diamond Head",
            "itinerary": [
                {
                    "activity": "diamond head hike",
                    "category": "recreation",
                    "cost_estimate": 5,
                    "coordinates": (21.2619, -157.8056),
                    "outdoor": True,
                    "description": "Check out the gorgeous views atop Hawaii's famous Diamond Head!"
                },
                {
                    "activity": "Bogart's Cafe",
                    "category": "food",
                    "cost_estimate": 20,
                    "coordinates": (21.26882, -157.81832),
                    "outdoor": False,
                    "description": "Grab some fuel after your hike with some acai bowls at Bogart's Cafe!"
                }
            ]
        }
    ]
}
