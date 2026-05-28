"""POI module – point-of-interest search."""

from __future__ import annotations

from typing import Any, Optional

from transcend_sdk.models import POI, POISearchResponse
from transcend_sdk.modules._base import BaseModule


class POIModule(BaseModule):
    """Interact with the /poi/ endpoints."""

    # -- nearby -------------------------------------------------------------

    def nearby(
        self,
        lat: float,
        lon: float,
        *,
        type: Optional[str] = None,
        radius: Optional[float] = None,
    ) -> POISearchResponse:
        params: dict[str, Any] = {"lat": lat, "lon": lon}
        if type is not None:
            params["type"] = type
        if radius is not None:
            params["radius"] = radius
        data = self._get("/poi/search/nearby", params=params)
        return POISearchResponse(results=self._parse(data), raw=data)

    async def anearby(
        self,
        lat: float,
        lon: float,
        *,
        type: Optional[str] = None,
        radius: Optional[float] = None,
    ) -> POISearchResponse:
        params: dict[str, Any] = {"lat": lat, "lon": lon}
        if type is not None:
            params["type"] = type
        if radius is not None:
            params["radius"] = radius
        data = await self._aget("/poi/search/nearby", params=params)
        return POISearchResponse(results=self._parse(data), raw=data)

    # -- city ---------------------------------------------------------------

    def city(self, city: str, *, type: Optional[str] = None) -> POISearchResponse:
        params: dict[str, Any] = {"city": city}
        if type is not None:
            params["type"] = type
        data = self._get("/poi/search/city", params=params)
        return POISearchResponse(results=self._parse(data), raw=data)

    async def acity(self, city: str, *, type: Optional[str] = None) -> POISearchResponse:
        params: dict[str, Any] = {"city": city}
        if type is not None:
            params["type"] = type
        data = await self._aget("/poi/search/city", params=params)
        return POISearchResponse(results=self._parse(data), raw=data)

    # -- helper -------------------------------------------------------------

    @staticmethod
    def _parse(data: Any) -> list[POI]:
        items = data if isinstance(data, list) else data.get("results", [])
        return [
            POI(
                id=p.get("id", ""),
                name=p.get("name", ""),
                type=p.get("type", ""),
                lat=p.get("lat", 0),
                lon=p.get("lon", 0),
                address=p.get("address"),
                raw=p,
            )
            for p in items
        ]
