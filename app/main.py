from fastapi import FastAPI, HTTPException, status

from app import storage
from app.models import Route, RouteCreate

app = FastAPI(title="Transport Service", version="1.0.0")


@app.get("/api/v1/routes/", response_model=list[Route], status_code=200)
def get_routes():
    return storage.list_routes()


@app.get(
    "/api/v1/routes/{route_id}",
    response_model=Route,
    responses={404: {"description": "Route not found"}},
)
def get_route(route_id: int):
    route = storage.get_route(route_id)
    if route is None:
        raise HTTPException(status_code=404, detail="Route not found")
    return route


@app.post(
    "/api/v1/routes/",
    response_model=Route,
    status_code=status.HTTP_201_CREATED,
    responses={400: {"description": "Invalid input"}},
)
def create_route(data: RouteCreate):
    return storage.create_route(data)


@app.delete(
    "/api/v1/routes/{route_id}",
    status_code=204,
    responses={404: {"description": "Route not found"}},
)
def delete_route(route_id: int):
    if not storage.delete_route(route_id):
        raise HTTPException(status_code=404, detail="Route not found")
