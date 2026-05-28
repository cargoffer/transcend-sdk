"""Traffic module – incidents, along-path, and radar."""

from __future__ import annotations

from typing import Any, Optional

from transcend_sdk.models import (
    TrafficAlongPathRequest,
    TrafficIncident,
    TrafficNearbyResponse,
    TrafficRadarItem,
)
from transcend_sdk.modules._base import BaseModule


class TrafficModule(BaseModule):
    """Interact with the /traffic/ endpoints."""

    # -- nearby incidents ---------------------------------------------------

    def nearby(self, lat: float, lon: float, radius: Optional[float] = None) -> TrafficNearbyResponse:
        params: dict[str, Any] = {"lat": lat, "lon": lon}
        if radius is not None:
            params["radius"] = radius
        data = self._get("/traffic/nearby", params=params)
        incidents = [
            TrafficIncident(
                id=i.get("id", ""),
                type=i.get("type", ""),
                description=i.get("description", ""),
                lat=i.get("lat", 0),
                lon=i.get("lon", 0),
                severity=i.get("severity"),
                raw=i,
            )
            for i in data.get("incidents", data if isinstance(data, list) else [])
        ]
        return TrafficNearbyResponse(incidents=incidents, raw=data)

    async def anearby(self, lat: float, lon: float, radius: Optional[float] = None) -> TrafficNearbyResponse:
        params: dict[str, Any] = {"lat": lat, "lon": lon}
        if radius is not None:
            params["radius"] = radius
        data = await self._aget("/traffic/nearby", params=params)
        incidents = [
            TrafficIncident(
                id=i.get("id", ""),
                type=i.get("type", ""),
                description=i.get("description", ""),
                lat=i.get("lat", 0),
                lon=i.get("lon", 0),
                severity=i.get("severity"),
                raw=i,
            )
            for i in data.get("incidents", data if isinstance(data, list) else [])
        ]
        return TrafficNearbyResponse(incidents=incidents, raw=data)

    # -- along path ---------------------------------------------------------

    def along_path(self, polyline: str) -> list[TrafficIncident]:
        data = self._post("/traffic/getAlongPath", json={"polyline": polyline})
        items = data if isinstance(data, list) else data.get("incidents", [])
        return [
            TrafficIncident(
                id=i.get("id", ""),
                type=i.get("type", ""),
                description=i.get("description", ""),
                lat=i.get("lat", 0),
                lon=i.get("lon", 0),
                severity=i.get("severity"),
                raw=i,
            )
            for i in items
        ]

    async def aalong_path(self, polyline: str) -> list[TrafficIncident]:
        data = await self._apost("/traffic/getAlongPath", json={"polyline": polyline})
        items = data if isinstance(data, list) else data.get("incidents", [])
        return [
            TrafficIncident(
                id=i.get("id", ""),
                type=i.get("type", ""),
                description=i.get("description", ""),
                lat=i.get("lat", 0),
                lon=i.get("lon", 0),
                severity=i.get("severity"),
                raw=i,
            )
            for i in items
        ]

    # -- radar nearby -------------------------------------------------------

    def radar_nearby(self, lat: float, lon: float, radius: Optional[float] = None) -> list[TrafficRadarItem]:
        params: dict[str, Any] = {"lat": lat, "lon": lon}
        if radius is not None:
            params["radius"] = radius
        data = self._get("/traffic/radar/nearby", params=params)
        items = data if isinstance(data, list) else data.get("radars", [])
        return [
            TrafficRadarItem(
                id=r.get("id", ""),
                lat=r.get("lat", 0),
                lon=r.get("lon", 0),
                speed_limit=r.get("speed_limit"),
                type=r.get("type"),
                raw=r,
            )
            for r in items
        ]

    async def aradar_nearby(self, lat: float, lon: float, radius: Optional[float] = None) -> list[TrafficRadarItem]:
        params: dict[str, Any] = {"lat": lat, "lon": lon}
        if radius is not None:
            params["radius"] = radius
        data = await self._aget("/traffic/radar/nearby", params=params)
        items = data if isinstance(data, list) else data.get("radars", [])
        return [
            TrafficRadarItem(
                id=r.get("id", ""),
                lat=r.get("lat", 0),
                lon=r.get("lon", 0),
                speed_limit=r.get("speed_limit"),
                type=r.get("type"),
                raw=r,
            )
            for r in items
        ]
