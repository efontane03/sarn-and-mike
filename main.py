from fastapi import FastAPI, Query
from typing import List, Optional
from datetime import datetime

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "FastAPI is installed and running!"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/allocations/search-nearby")
async def search_allocations_nearby(
    lat: float,
    lon: float,
    radius_km: float = 25,
    bottle_ids: Optional[List[str]] = Query(default=None),
    max_price_cents: Optional[int] = None,
):
    # TEMP: dummy data until you hook up a real DB
    return {
        "results": [
            {
                "store_name": "Example Bottle Shop",
                "store_address": "123 Main St, Atlanta, GA 30303",
                "store_lat": lat,
                "store_lon": lon,
                "distance_km": 4.2,
                "bottle_id": "btl_blantons",
                "bottle_brand": "Buffalo Trace",
                "bottle_name": "Blanton's Single Barrel",
                "bottle_size_ml": 750,
                "price_cents": 14999,
                "msrp_cents": 6999,
                "rarity_score": 7,
                "in_stock_detected_at": datetime.utcnow().isoformat() + "Z",
            }
        ]
    }
