"""Stations module – fuel stations nearby, best prices, by province."""

from __future__ import annotations

from typing import Any, Optional

from transcend_sdk.models import (
    BestPrice,
    BestPricesResponse,
    FuelStation,
    StationsNearbyResponse,
)
from transcend_sdk.modules._base import BaseModule


class StationsModule(BaseModule):
    """Interact with the /stations/ endpoints."""

    # -- nearby -------------------------------------------------------------

    def nearby(
        self,
        lat: float,
        lon: float,
        *,
        radius: Optional[float] = None,
        fuel_type: Optional[str] = None,
    ) -> StationsNearbyResponse:
        params: dict[str, Any] = {"lat": lat, "lon": lon}
        if radius is not None:
            params["radius"] = radius
        if fuel_type is not None:
            params["fuel_type"] = fuel_type
        data = self._get("/stations/nearby", params=params)
        stations = self._parse_stations(data)
        return StationsNearbyResponse(stations=stations, raw=data)

    async def anearby(
        self,
        lat: float,
        lon: float,
        *,
        radius: Optional[float] = None,
        fuel_type: Optional[str] = None,
    ) -> StationsNearbyResponse:
        params: dict[str, Any] = {"lat": lat, "lon": lon}
        if radius is not None:
            params["radius"] = radius
        if fuel_type is not None:
            params["fuel_type"] = fuel_type
        data = await self._aget("/stations/nearby", params=params)
        stations = self._parse_stations(data)
        return StationsNearbyResponse(stations=stations, raw=data)

    # -- best prices --------------------------------------------------------

    def best_prices(self, fuel_type: Optional[str] = None) -> BestPricesResponse:
        params: dict[str, Any] = {}
        if fuel_type is not None:
            params["fuel_type"] = fuel_type
        data = self._get("/stations/best-prices", params=params or None)
        prices = self._parse_best_prices(data)
        return BestPricesResponse(prices=prices, raw=data)

    async def abest_prices(self, fuel_type: Optional[str] = None) -> BestPricesResponse:
        params: dict[str, Any] = {}
        if fuel_type is not None:
            params["fuel_type"] = fuel_type
        data = await self._aget("/stations/best-prices", params=params or None)
        prices = self._parse_best_prices(data)
        return BestPricesResponse(prices=prices, raw=data)

    # -- by province --------------------------------------------------------

    def province(self, province: str) -> StationsNearbyResponse:
        data = self._get("/stations/province", params={"province": province})
        stations = self._parse_stations(data)
        return StationsNearbyResponse(stations=stations, raw=data)

    async def aprovince(self, province: str) -> StationsNearbyResponse:
        data = await self._aget("/stations/province", params={"province": province})
        stations = self._parse_stations(data)
        return StationsNearbyResponse(stations=stations, raw=data)

    # -- helpers ------------------------------------------------------------

    @staticmethod
    def _parse_stations(data: Any) -> list[FuelStation]:
        items = data if isinstance(data, list) else data.get("stations", [])
        return [
            FuelStation(
                id=s.get("id", ""),
                name=s.get("name", ""),
                brand=s.get("brand"),
                lat=s.get("lat", 0),
                lon=s.get("lon", 0),
                fuel_type=s.get("fuel_type"),
                price=s.get("price"),
                address=s.get("address"),
                raw=s,
            )
            for s in items
        ]

    @staticmethod
    def _parse_best_prices(data: Any) -> list[BestPrice]:
        items = data if isinstance(data, list) else data.get("prices", [])
        result: list[BestPrice] = []
        for p in items:
            station = None
            if "station" in p and isinstance(p["station"], dict):
                station = FuelStation(
                    id=p["station"].get("id", ""),
                    name=p["station"].get("name", ""),
                    raw=p["station"],
                )
            result.append(
                BestPrice(
                    fuel_type=p.get("fuel_type", ""),
                    price=p.get("price", 0),
                    station=station,
                    raw=p,
                )
            )
        return result
