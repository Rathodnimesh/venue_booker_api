from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Venue(BaseModel):
    name: str
    city: str
    venue_type: str
    capacity: int = Field(ge=10)
    price_per_day: float = Field(gt=0)
    is_outdoor: bool


venues = []

@app.get("/venues")
def get_venues():
    return venues

@app.post("/venues")
def add_venue(venue: Venue):
    venues.append(venue)
    return venue