from app.models import Route, RouteCreate

routes: dict[int, Route] = {}
_next_id = 1


def list_routes() -> list[Route]:
    return list(routes.values())


def get_route(route_id: int) -> Route | None:
    return routes.get(route_id)


def create_route(data: RouteCreate) -> Route:
    global _next_id
    route = Route(id=_next_id, **data.model_dump())
    routes[_next_id] = route
    _next_id += 1
    return route


def delete_route(route_id: int) -> bool:
    return routes.pop(route_id, None) is not None
