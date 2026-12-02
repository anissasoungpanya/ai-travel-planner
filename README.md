### AI Travel Planner

An AI agents that takes ambiguous trip requests, and turns it into a realistic day-by-day itinerary that considers your budget, interests, and travel style. The agent can also adjust the itinerary when plans change, such as due to weather, cancellations, etc.

## Problem
Planning a trip to a new destination can oftentimes be very stressful. You're met with a multitude of possiblities of activities, landmarks and more. In addition, while going through these possiblities, you must consider budget, transit, reviews and more. Generic AI chatbots can be used to map out an itinerary, but require more work when considering:
- distance and travel time between destinations, as well as opening and closing hours
- budget
- adapting to changes such as weather delays and cancellations

The AI Travel Planner will take an ambiguous prompt like "Plan a five-day trip to Japan. I enjoy fashion, food and art. Keep the budget within x amount." and turns it into an organized itinerary, based on real place data. It groups activities by area, estimates cost and time where data exists, and edits the plan without rewritng the entire itinerary.

## Target Users
Primary: Travelers planning trips with a specific budget in mind who want a solid day-by-day itinerary to refer to.

Secondary: Travelers who are mid-trip and need to adjust activities for a day or days due to unexpected circumstances

## MVP Scope
In Scope (By Dec 31)
- One destination region (Hawaii: Honolulu and Maui): so destination data is manageable
- Structured requirements (destination, trip length, budget, interests, transport style) for prompts to be organized into, filling in missing requirements with follow-up questions
- Destination knowledge via RAG over travel guide content
- Activity and restaurant candidates from a places API
- Day-by-day itinerary that only uses real places returned by tools
- Stops grouped geographically per day 
- Travel-time and budget estimates where data is available, marking unknowns
- Edit the itinerary (swap, remove, or add a stop)
- Advanced: "It's raining tomorrow" The agent checks the forecast and replaces only the outdoor activities with indoor options
- Saved user preferences
- Web UI with itinerary and map view

## Out of scope for now
- Booking flights, hotels or tickets
- Live prices or availability 
- Multi-country trips and group trips
- Multiple user accounts
- Live location tracking to display nearby activities

## User Journey
1. Describe the trip and preferences
2. Agent asks follow-up questions for any requirements not stated
3. Agent retrieves destination info and searches for matching activities and restaurants
4. Agent groups candidates by area and builds a day-by-day itinerary with time and cost estimates
5. User sees each day as a list and on a map, with estimates and any missing data flagged
6. User requests any changes or additions based on given itinerary, changing only what needs to be changed
7. Agent reviews info and makes changes to itinerary accordingly
8. The trip and user's preferences are stored for next time

## Planned Architecture
React UI -> 
FastAPI backend -> 
Agent workflow (tool calling)
    - collect requirements      (LLM + structured output)
    - retrieve_destination_info     (RAG: vector store)
    - search_places     (places API)
    - group_by_location     (geosplatial clustering)
    - estimate_travel       (routing API/distance fallback)
    - check_weather     (weather API)
    - build_itinerary    (LLM + validator)
    PostgreSQL: users, preferences, trips, itinerary items, places

## Tech Stack
Python · FastAPI · Pydantic · PostgreSQL · Chroma or pgvector · LLM API (OpenAI or Anthropic) · places, routing and weather APIs · React · Leaflet · Docker

## Project structure

```
ai-travel-architect/
├── backend/
│   ├── models.py          # Shared constants: categories, pace, budget levels, required fields, data shapes
│   ├── requirements.py    # Turns a trip request into a structured request; finds missing details
│   ├── destinations.py    # Destination tips by interest (RAG over travel guides in Week 3)
│   ├── places.py          # Searches candidate places by area and category (places API in Week 2)
│   ├── geo.py             # Groups places by area; distance calculations coming Week 3
│   ├── itinerary.py       # Builds the day-by-day plan from the request and grouped places
│   ├── pipeline.py        # Runs the full flow: request → places → grouping → itinerary
│   └── fixtures/
│       ├── sample_request.py   # Sample Hawaii request (raw text + expected structured version) and a vague request
│       ├── sample_places.py    # Candidate places across Honolulu and Maui
│       └── sample_trip.py      # Sample 2-day itinerary
└── practice/
    └── day2_collections.py     # Python collections practice using the sample trip
```

**Current status:** walking skeleton. Every module has its final function names and documented inputs and outputs. `places`, `geo` grouping and missing-field checks are implemented; the others return fixture data until their scheduled week. Run the pipeline from the repo root:

```bash
python -m backend.pipeline
```