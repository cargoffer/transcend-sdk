"""Tolls module – toll cost calculation, operators, highways."""

from __future__ import annotations

from typing import Any, Optional

from transcend_sdk.models import (
    TollCalculation,
    TollCalculationRequest,
    TollHighway,
    TollLocation,
    TollOperator,
)
from transcend_sdk.modules._base import BaseModule


class TollsModule(BaseModule):
    """Interact with the /tolls/ endpoints."""

    # -- calculate ----------------------------------------------------------

    def calculate(
        self,
        origin: dict[str, Any],
        destination: dict[str, Any],
        vehicle_category: Optional[str] = None,
    ) -> TollCalculation:
        import json as _json
        params: dict[str, Any] = {
            "origin": _json.dumps(origin),
            "destination": _json.dumps(destination),
        }
        if vehicle_category is not None:
            params["vehicle_category"] = vehicle_category
        data = self._get("/tolls/costs", params=params)
        tolls = [
            TollLocation(
                name=t.get("name", ""),
                lat=t.get("lat", 0),
                lon=t.get("lon", 0),
                price=t.get("price", 0),
            )
            for t in data.get("tolls", [])
        ]
        return TollCalculation(
            total_cost=data.get("total_cost", 0),
            currency=data.get("currency", "EUR"),
            tolls=tolls,
            raw=data,
        )

    async def acalculate(
        self,
        origin: dict[str, Any],
        destination: dict[str, Any],
        vehicle_category: Optional[str] = None,
    ) -> TollCalculation:
        body: dict[str, Any] = {"origin": origin, "destination": destination}
        if vehicle_category is not None:
            body["vehicle_category"] = vehicle_category
        data = await self._apost("/tolls/calculate", json=body)
        tolls = [
            TollLocation(
                name=t.get("name", ""),
                lat=t.get("lat", 0),
                lon=t.get("lon", 0),
                price=t.get("price", 0),
            )
            for t in data.get("tolls", [])
        ]
        return TollCalculation(
            total_cost=data.get("total_cost", 0),
            currency=data.get("currency", "EUR"),
            tolls=tolls,
            raw=data,
        )

    # -- operators ----------------------------------------------------------

    def operators(self) -> list[TollOperator]:
        data = self._get("/tolls/operators")
        items = data if isinstance(data, list) else data.get("operators", [])
        return [
            TollOperator(id=o.get("id", ""), name=o.get("name", ""), raw=o)
            for o in items
        ]

    async def aoperators(self) -> list[TollOperator]:
        data = await self._aget("/tolls/operators")
        items = data if isinstance(data, list) else data.get("operators", [])
        return [
            TollOperator(id=o.get("id", ""), name=o.get("name", ""), raw=o)
            for o in items
        ]

    # -- highways -----------------------------------------------------------

    def highways(self) -> list[TollHighway]:
        data = self._get("/tolls/highways")
        items = data if isinstance(data, list) else data.get("highways", [])
        return [
            TollHighway(
                id=h.get("id", ""),
                name=h.get("name", ""),
                operator_id=h.get("operator_id"),
                raw=h,
            )
            for h in items
        ]

    async def ahighways(self) -> list[TollHighway]:
        data = await self._aget("/tolls/highways")
        items = data if isinstance(data, list) else data.get("highways", [])
        return [
            TollHighway(
                id=h.get("id", ""),
                name=h.get("name", ""),
                operator_id=h.get("operator_id"),
                raw=h,
            )
            for h in items
        ]
