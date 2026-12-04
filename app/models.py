from pydantic import BaseModel


class RouteCreate(BaseModel):
    name: str
    start_station: str
    end_station: str
    distance_km: float


class Route(RouteCreate):
    id: int
