from fastapi import FastAPI, Response, HTTPException
from pydantic import BaseModel
from backend.models import TripRequest, Trip
from backend.storage import save_trip, get_trip, list_trips
from backend.pipeline import plan_trip

class TripCreate(BaseModel):
    request_text: str

class TripOut(BaseModel):
    id: int
    status: str
    request: TripRequest
    assumed: dict


class NeedsInfoOut(BaseModel):
    status: str
    questions: list[str]
    request: TripRequest
    assumed: dict

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

# Create and save a new trip
@app.post("/trips", status_code=201, response_model=TripOut | NeedsInfoOut)
def create_trip(body: TripCreate, response: Response):
    created_trip = plan_trip(body.request_text)
    if created_trip["status"] == "needs_info":
        response.status_code = 200
        return created_trip

    trip_id = save_trip(created_trip)
    return {"id": trip_id, **created_trip}

# Get a list of all existing trips
@app.get("/trips", response_model=list[TripOut])
def read_trips():
    return list_trips()

# Get a specific trip
@app.get("/trips/{trip_id}", response_model=TripOut)
def read_trip(trip_id: int):
    trip = get_trip(trip_id)
    if trip is None:
        raise HTTPException(status_code=404, detail=f"Trip {trip_id} not found")
    return trip