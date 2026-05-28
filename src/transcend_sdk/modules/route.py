"""Route module – route planning endpoints."""

from __future__ import annotations

from typing import Any, Optional

from transcend_sdk.models import RouteResponse
from transcend_sdk.modules._base import BaseModule


class RouteModule(BaseModule):
    """Interact with the /route/ endpoints."""

    def calculate(
        self,
        origin_lat: float,
        origin_lon: float,
        destiny_lat: float,
        destiny_lon: float,
        *,
        waypoints: Optional[str] = None,
        vehicle_type: Optional[str] = None,
        avoid_tolls: Optional[bool] = None,
        date: Optional[str] = None,
    ) -> RouteResponse:
        """Calculate a route between two points (sync)."""
        params: dict[str, Any] = {
            "origin_lat": origin_lat,
            "origin_lon": origin_lon,
            "destiny_lat": destiny_lat,
            "destiny_lon": destiny_lon,
        }
        if waypoints is not None:
            params["waypoints"] = waypoints
        if vehicle_type is not None:
            params["vehicle_type"] = vehicle_type
        if avoid_tolls is not None:
            params["avoid_tolls"] = str(avoid_tolls).lower()
        if date is not None:
            params["date"] = date

        data = self._get("/route/", params=params)
        return RouteResponse(
            distance=data.get("distance", 0),
            duration=data.get("duration", 0),
            polyline=data.get("polyline", ""),
            raw=data,
        )

    async def acalculate(
        self,
        origin_lat: float,
        origin_lon: float,
        destiny_lat: float,
        destiny_lon: float,
        *,
        waypoints: Optional[str] = None,
        vehicle_type: Optional[str] = None,
        avoid_tolls: Optional[bool] = None,
        date: Optional[str] = None,
    ) -> RouteResponse:
        """Calculate a route between two points (async)."""
        params: dict[str, Any] = {
            "origin_lat": origin_lat,
            "origin_lon": origin_lon,
            "destiny_lat": destiny_lat,
            "destiny_lon": destiny_lon,
        }
        if waypoints is not None:
            params["waypoints"] = waypoints
        if vehicle_type is not None:
            params["vehicle_type"] = vehicle_type
        if avoid_tolls is not None:
            params["avoid_tolls"] = str(avoid_tolls).lower()
        if date is not None:
            params["date"] = date

        data = await self._aget("/route/", params=params)
        return RouteResponse(
            distance=data.get("distance", 0),
            duration=data.get("duration", 0),
            polyline=data.get("polyline", ""),
            raw=data,
        )
