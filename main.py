from datetime import datetime, timezone
from typing import List, Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Sarn Allocation API", version="1.0.1")

# Allow requests from anywhere (ChatGPT will be calling this from outside Railway)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


class AllocationResult(BaseModel):
    store_name: str
    store_address: str
    store_lat: float
    store_lon: float
    distance_km: float
    bottle_id: str
    bottle_brand: str
    bottle_name: str
    bottle_size_ml: int
    price_cents: int
    msrp_cents: int
    rarity_score: int
    in_stock_detected_at: datetime


class AllocationResponse(BaseModel):
    results: List[AllocationResult]


@app.get("/allocations/search-nearby", response_model=AllocationResponse)
async def search_allocations_nearby(
    lat: float,
    lon: float,
    radius_km: float = 25,
    bottle_ids: Optional[List[str]] = None,
    max_price_cents: Optional[int] = None,
):
    """
    Demo implementation: always returns a single example allocation.
    ChatGPT will turn this into a human-readable answer.
    """
    detected_at = datetime.now(timezone.utc)

    result = AllocationResult(
        store_name="Example Bottle Shop",
        store_address="123 Main St, Atlanta, GA 30303",
        store_lat=33.75,
        store_lon=-84.39,
        distance_km=4.2,
        bottle_id="btl_blantons",
        bottle_brand="Buffalo Trace",
        bottle_name="Blanton's Single Barrel",
        bottle_size_ml=750,
        price_cents=14999,
        msrp_cents=6999,
        rarity_score=7,
        in_stock_detected_at=detected_at,
    )

    return AllocationResponse(results=[result])
